#!/usr/bin/env python3
"""Rebuild one story in one language and take its pictures.

    demo/run.sh <story> <lang> [--only id,id] [--check] [--keep]

The story file is played from top to bottom in a fresh copy of the base database: every data step,
UI step and picture happens in the order in which it is written there. See demo/README.md.
"""
import argparse
import base64
import datetime
import glob
import html
import io
import json
import os
import re
import shutil
import socket
import subprocess
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent
OWL = os.environ['OWL_SOURCE']
sys.path[:0] = [OWL, str(HERE / 'lib')]

import openpyxl  # noqa: E402
import yaml  # noqa: E402
import odoo  # noqa: E402
from odoo import SUPERUSER_ID, Command, api  # noqa: E402
import clock  # noqa: E402
import drawings  # noqa: E402
import mark  # noqa: E402
import paper  # noqa: E402
from PIL import Image, ImageChops, WebPImagePlugin  # noqa: E402,F401  (Odoo unloads the WebP plugin)

LANGS = ('en', 'hu', 'es', 'ro')
CROPS = {  # names for the usual cut-outs
    'form': [0, '.o_control_panel', '.o_form_sheet_bg'],
    'list': [0, '.o_control_panel', '.o_list_table'],
    'kanban': [0, '.o_control_panel', '.o_kanban_record:not(.o_kanban_ghost)'],
    'modal': [0, '.modal-content'],
    'buttons': [8, '.o-form-buttonbox'],
    'tab': [8, '.o_notebook'],
    'header': [0, '.o_control_panel', '.o_form_statusbar', '.oe_title, .o_form_sheet .o_group'],
}
PASSWORD = 'demo'  # local throw-away databases only


def stay_local():
    """Nothing may leave this computer: no emails, no calls to outside services."""
    connect = socket.socket.connect

    def only_local(self, address):
        if self.family != socket.AF_UNIX and address[0] not in ('127.0.0.1', '::1', 'localhost'):
            raise ConnectionRefusedError(f'The demo stays local, no connection to {address[0]}')
        return connect(self, address)
    socket.socket.connect = only_local


def image_path(sid, lang):
    """content/screenshots/<first word of the id>/<id>[.<lang>].webp, English without a suffix."""
    suffix = '' if lang == 'en' else f'.{lang}'
    return DOCS / 'content' / 'screenshots' / sid.split('-')[0] / f'{sid}{suffix}.webp'


def store(raw, marks, sid, lang, check=False):
    """Keep the clean picture with the places of its marks, and replace the marked one only when it looks different."""
    target, clean = image_path(sid, lang), Path(os.environ['DEMO_DATA']) / 'clean' / f'{sid}.{lang}.png'
    picture = Image.open(raw).convert('RGB')
    if not check:
        clean.parent.mkdir(exist_ok=True)
        if Path(raw) != clean:
            shutil.copy(raw, clean)
            clean.with_suffix('.json').write_text(json.dumps(marks))
    new = mark.draw(picture, **marks)
    old = Image.open(target).convert('RGB') if target.exists() else None
    if old and old.size == new.size and not ImageChops.difference(old, new).getbbox():
        return 'same'
    if not check:
        target.parent.mkdir(parents=True, exist_ok=True)
        data = io.BytesIO()
        new.save(data, 'WEBP', lossless=True, quality=100, method=6)
        target.write_bytes(data.getvalue())
    return 'changed' if old else 'new'


def redraw_marks():
    for clean in sorted((Path(os.environ['DEMO_DATA']) / 'clean').glob('*.png')):
        sid, lang = clean.stem.rsplit('.', 1)
        print(lang, store(clean, json.loads(clean.with_suffix('.json').read_text()), sid, lang), sid)


def first_pictures():
    """Ids of the first picture of every page. They show the whole window with the menu, the others are cropped."""
    found = (re.search(r'^ *\.\. screenshot:: (\S+)', page.read_text('utf8'), re.M)
             for page in (DOCS / 'content').rglob('*.rst'))
    return {match[1] for match in found if match}


class Browser:
    def __init__(self, conf):
        env = dict(os.environ)
        env.setdefault('DEMO_PLAYWRIGHT', next(iter(glob.glob(
            os.path.expanduser('~/.npm/_npx/*/node_modules/playwright'))), ''))
        env.setdefault('DEMO_CHROMIUM', next(iter(sorted(glob.glob(os.path.expanduser(
            '~/Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/*.app/Contents/MacOS/*')), reverse=True)), ''))
        self.proc = subprocess.Popen(['node', str(HERE / 'lib' / 'browser.cjs'), json.dumps(conf)],
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=env)
        self._answer()

    def _answer(self):
        line = self.proc.stdout.readline()
        if not line:
            raise RuntimeError('the browser process stopped')
        answer = json.loads(line)
        if 'error' in answer:
            raise RuntimeError(answer['error'])
        return answer

    def __call__(self, name, arg):
        self.proc.stdin.write(json.dumps([name, arg]) + '\n')
        self.proc.stdin.flush()
        return self._answer()

    def close(self):
        self.proc.stdin.close()
        self.proc.wait(20)


class Story:
    def __init__(self, name, lang, only=None, check=False, port=18200):
        self.world = yaml.safe_load((HERE / 'world.yml').read_text('utf8'))
        self.story = yaml.safe_load((HERE / 'story' / f'{name}.yml').read_text('utf8'))
        self.lang, self.only, self.check, self.port = lang, only, check, port
        self.conf = self.world['langs'][lang]
        self.db = f'docdemo_{name}_{lang}'
        self.today = datetime.datetime.fromisoformat(self.world['story_date']).replace(hour=self.conf['hour'])
        self.ids, self.models, self.result = {}, {}, {}
        self.first = first_pictures()

    # -- values --------------------------------------------------------------------------------------
    def value(self, val):
        """@key -> id, @xml:module.name -> id, {en: .., hu: ..} -> this language, lists of dicts -> lines."""
        if isinstance(val, str) and val.startswith('@xml:'):
            return self.env.ref(val[5:]).id
        if isinstance(val, str) and val.startswith('@'):
            return self.ids[val[1:]]
        if isinstance(val, dict) and set(val) == set(LANGS):
            return self.value(val[self.lang])
        if isinstance(val, dict) and set(val) == {'day'}:
            return self.today + datetime.timedelta(days=val['day'])
        if isinstance(val, dict) and set(val) == {'amount'}:
            return val['amount'][self.conf['currency']]
        if isinstance(val, dict) and set(val) == {'pdf'}:
            spec = val['pdf']
            return paper.make_pdf(self.value(spec['title']), [self.value(line) for line in spec.get('lines', [])],
                                  [(self.value(label), name) for label, name in spec.get('fields', [])])
        if isinstance(val, dict) and set(val) == {'image'}:
            return drawings.product_image(val['image'])
        if isinstance(val, dict) and set(val) == {'label'}:  # what a field is called in this language
            model, name = val['label']
            return self.env[model].with_context(lang=self.conf['code']).fields_get([name])[name]['string']
        if isinstance(val, dict) and set(val) == {'xlsx'}:
            return self.sheet_file(val['xlsx'])
        if isinstance(val, dict) and set(val) == {'search'}:
            model, domain = val['search']
            return self.env[model].search([tuple(self.value(v) for v in term) if isinstance(term, list) else term
                                           for term in domain], limit=1).id
        if isinstance(val, dict) and set(val) == {'field'}:
            key, name = val['field']
            value = self.env[self.models[key]].browse(self.ids[key])[name]
            return value.id if isinstance(value, odoo.models.BaseModel) else value
        if isinstance(val, list) and val and all(isinstance(v, dict) for v in val):
            return [Command.create({k: self.value(v) for k, v in line.items()}) for line in val]
        if isinstance(val, list):
            return [Command.set([self.value(v) for v in val])]
        return val

    def sheet_file(self, rows):
        book = openpyxl.Workbook()
        for row in rows:
            book.active.append([self.value(cell) for cell in row])
        target = os.path.join(self.tmp, 'import.xlsx')
        book.save(target)
        return target

    def keep(self, key, record):
        self.ids[key], self.models[key] = record.id, record._name

    def at(self, days):
        self.env.cr.commit()
        moment = self.today + datetime.timedelta(days=days or 0)
        clock.move(moment)
        self.env.cr._now = None
        return moment

    # -- the world -----------------------------------------------------------------------------------
    def build_world(self):
        env, conf, lang, world = self.env, self.conf, self.lang, self.world
        self.at(-60)
        country = env.ref('base.' + conf['country'])
        currency = env['res.currency'].with_context(active_test=False).search([('name', '=', conf['currency'])])
        currency.active = True
        company = env.ref('base.main_company')
        vals = dict(world['company'][lang])
        state = vals.pop('state', None)
        company.write({**vals, 'country_id': country.id, 'state_id': env.ref(state).id if state else False,
                       'currency_id': currency.id, 'email': world['company_email'], 'phone': False,
                       'website': 'https://eyssen.example',
                       'logo': base64.b64encode((Path(OWL) / world['company_logo']).read_bytes()),
                       'iap_enrich_auto_done': True})  # no lookup of the company at an online service
        env['account.chart.template'].try_loading(conf['chart'], company, install_demo=False)
        if tax := dict(world['sales_tax'].get(lang, {})):
            group = tax.pop('group')
            company.account_sale_tax_id.write({**tax, 'invoice_label': tax['name']})
            company.account_sale_tax_id.tax_group_id.name = group
        env['product.pricelist'].with_context(active_test=False).search([]).write({'currency_id': currency.id})
        user = env.ref('base.user_admin')
        user.write({'name': world['user'][lang], 'lang': conf['code'], 'tz': conf['tz'], 'password': PASSWORD,
                    'email': 'sales@eyssen.example', 'signature': False, 'eyssen_color_scheme': 'light'})
        if 'stock.warehouse' in env:
            env['stock.warehouse'].search([]).write({'name': vals['name']})
        # The colour of an avatar depends on the creation date, which comes from the base database.
        env.flush_all()
        env.cr.execute("UPDATE res_users SET create_date = %s WHERE id = %s", (self.today, user.id))
        env.cr.execute("UPDATE res_partner SET create_date = %s WHERE id = %s", (self.today, user.partner_id.id))
        env.invalidate_all()
        env['ir.cron'].search([]).write({'active': False})
        env['ir.mail_server'].search([]).write({'active': False})
        env['ir.config_parameter'].set_param('iap.endpoint', 'http://127.0.0.1:9')
        self.user = user

        def partner(key, spec, parent=None):
            record = env['res.partner'].create({
                'name': spec['name'][lang], 'is_company': spec.get('company', False), 'lang': conf['code'],
                'parent_id': parent.id if parent else False, 'type': spec.get('type', 'contact'),
                'country_id': country.id, 'state_id': env.ref(conf['state']).id if 'state' in conf else False,
                'email': spec.get('email', False),
                **{f: spec[f][lang] for f in ('street', 'city', 'zip') if f in spec}})
            self.keep(key, record)
            for child_key, child in spec.get('children', {}).items():
                partner(child_key, child, record)

        for key, spec in world['partners'].items():
            partner(key, spec)
        for key, spec in world['products'].items():
            price = spec['price'][conf['currency']]
            product = env['product.product'].create({
                'image_1920': drawings.product_image(key),
                'name': spec['name'][lang], 'type': 'consu', 'list_price': price,
                'standard_price': currency.round(price * spec['cost']), 'weight': round(spec['weight'] * conf.get('weight_factor', 1))})
            self.keep(key, product)
            self.keep(key + '_template', product.product_tmpl_id)
        env.cr.commit()

    def start_browser(self):
        """Started by the first step that needs it. An open page asks the server all the time and could
        put the user groups of before a settings step into the caches."""
        if self.browser:
            return
        self.env.cr.commit()
        self.env.registry.clear_all_caches()
        if not self.server:
            self.server = odoo.service.server.ThreadedServer(odoo.http.root)
            self.server.http_spawn()
        self.browser = Browser({
            'url': f'http://127.0.0.1:{self.port}', 'locale': self.conf['code'].replace('_', '-'),
            'tz': self.conf['tz'], 'login': 'admin', 'password': PASSWORD, 'now': self.today.isoformat() + 'Z'})

    # -- steps ---------------------------------------------------------------------------------------
    def step_sequence(self, s):
        self.env['ir.sequence'].search([('code', '=', s['code'])]).write({'number_next_actual': s['next']})

    def step_settings(self, s):
        self.env['res.config.settings'].create({k: self.value(v) for k, v in s.items()}).execute()

    def step_record(self, s):
        self.at(s.get('at'))
        record = self.env[s['model']].with_user(self.user).create({k: self.value(v) for k, v in s['values'].items()})
        self.keep(s['key'], record)
        for method in s.get('then', []):
            getattr(record, method)()

    def step_values_for(self, s):
        """The same values for several product attributes, kept as <attribute>_1, _2..."""
        for key in s['attributes']:
            for number, name in enumerate(s['names'], 1):
                self.keep(f'{key}_{number}', self.env['product.attribute.value'].create({
                    'attribute_id': self.ids[key], 'name': self.value(name), 'color': number,
                    'html_color': s['colors'][number - 1] if 'colors' in s else False}))

    def step_write(self, s):
        self.at(s.get('at'))
        self.env.invalidate_all()
        if s['key'].startswith('@xml:'):
            record = self.env.ref(s['key'][5:])
        else:
            record = self.env[self.models[s['key']]].with_user(self.user).browse(self.ids[s['key']])
        record.write({k: self.value(v) for k, v in s.get('values', {}).items()})
        for method in s.get('then', []):
            getattr(record, method)()

    def step_order(self, s):
        """Short form for a quotation."""
        moment = self.at(s.get('at'))
        products = {k: self.env['product.product'].browse(self.ids[k])
                    for k in [line[0] for line in s['lines']] + s.get('options', [])}
        order = self.env['sale.order'].with_user(self.user).create({
            'partner_id': self.ids[s['partner']], 'date_order': moment,
            'order_line': [Command.create({'product_id': products[k].id, 'product_uom_qty': qty})
                           for k, qty in s['lines']],
            'sale_order_option_ids': [Command.create({
                'product_id': products[k].id, 'name': products[k].name, 'quantity': 1,
                'uom_id': products[k].uom_id.id, 'price_unit': products[k].list_price}) for k in s.get('options', [])],
            **{k: self.value(v) for k, v in s.get('values', {}).items()}})
        self.keep(s['key'], order)
        for (product, _qty), line in zip(s['lines'], order.order_line):
            self.keep(f"{s['key']}_{product}", line)
        if s.get('then'):
            getattr(order, s['then'])()
            order.date_order = moment

    def path(self, s):
        if 'path' in s:  # may name records: /odoo/m-res.currency/@xml:base.EUR
            return re.sub(r'@[\w:.]+', lambda m: str(self.value(m[0])), self.value(s['path']))
        if s.get('website'):
            return self.env[self.models[s['record']]].browse(self.ids[s['record']]).website_url
        if s.get('portal'):
            return self.env[self.models[s['record']]].browse(self.ids[s['record']]).get_portal_url()
        action = s.get('open') or {'sale.order': 'sale.action_quotations_with_onboarding'}.get(self.models[s['record']])
        path = f'/odoo/action-{action}' if action else f"/odoo/m-{self.models[s['record']]}"
        if s.get('record'):
            path += f"/{self.ids[s['record']]}"
        return path + ('?debug=1' if s.get('debug') else '')

    def step_ui(self, s):
        self.env.cr.commit()
        s = self.short_forms(s)
        path = self.path(s)
        self.env.cr.commit()
        self.start_browser()
        self.browser('ui', {'path': path, 'do': self.ui_steps(s)})
        self.env.cr.commit()
        self.env.invalidate_all()

    def short_forms(self, s):
        """setting: x, tab: x, mark: x, crop: <name>, and %field for the widget of a field."""
        s = dict(s)
        if box := s.pop('setting', None):
            box = f'.o_setting_box:has({box})' if box[0] in '%.' else f'#{box}'
            box = f'{box} > .o_setting_left_pane, {box} > .o_setting_right_pane'
            s = {'open': 'base_setup.action_general_configuration', 'highlight': [box], 'crop': [box], 'pad': 14, **s}
        if tab := s.pop('tab', None):
            s['do'] = [{'click': f'a.nav-link[name={tab}]'}, *s.get('do', [])]
        if 'mark' in s:
            mark = s.pop('mark')
            s['highlight'] = mark if isinstance(mark, list) else [mark]
        if isinstance(s.get('crop'), str):
            if s['crop'] in CROPS:
                pad, *crop = CROPS[s['crop']]
                s = {'pad': pad, **s, 'crop': crop}
            else:
                s['crop'] = [s['crop']]

        def fields(value):
            if isinstance(value, str):
                return re.sub(r'%([a-z]\w*)', r'.o_field_widget[name=\1]', value)
            if isinstance(value, list):
                return [fields(v) for v in value]
            return value
        for name in ('highlight', 'crop', 'ready'):
            if name in s:
                s[name] = fields(s[name])
        s['do'] = [{verb: [fields(arg[0]), *arg[1:]] if isinstance(arg, list) else fields(arg)}
                   for step in s.get('do', []) for verb, arg in step.items()]
        return s

    def ui_steps(self, s):
        """Texts that are typed in may have language versions."""
        return [{verb: [arg[0], self.value(arg[1])] if isinstance(arg, list) else arg}
                for step in s.get('do', []) for verb, arg in step.items()]

    def step_shot(self, s):
        sid = s['id']
        if self.only and sid not in self.only:
            return
        self.at(0)
        s = self.short_forms(s)
        path = self.path(s)  # may write the access token of a portal page
        self.env.cr.commit()
        self.start_browser()
        self.browser('clock', {'now': self.today.isoformat() + 'Z'})
        raw = os.path.join(self.tmp, sid + '.png')
        try:
            answer = self.browser('shot', {'full': sid in self.first, **s, 'path': path, 'do': self.ui_steps(s), 'out': raw})
        except RuntimeError as e:
            if os.path.exists(raw + '.failed.png'):  # what the page looked like, to find the reason
                (Path(os.environ['DEMO_DATA']) / 'failed').mkdir(exist_ok=True)
                shutil.move(raw + '.failed.png', Path(os.environ['DEMO_DATA']) / 'failed' / f'{sid}.{self.lang}.png')
            self.result[sid] = f'FAILED {e}'
            return
        self.env.cr.commit()
        self.env.invalidate_all()  # the page may have saved something
        self.result[sid] = store(raw, {'marks': answer['marks'], 'numbered': s.get('numbered', False)}, sid, self.lang, self.check)

    def step_sheet(self, s):
        """Picture of a small spreadsheet. `mark` lists the columns to frame, from 1."""
        rows = [[html.escape(str(self.value(cell))) for cell in row] for row in s['rows']]
        columns = range(1, len(rows[0]) + 1)
        page = ('<meta charset="utf-8"><style>body{margin:24px;font:14px Arial;color:#1d2129}'
                'table{border-collapse:collapse}td,th{border:1px solid #c9ced6;padding:6px 14px;text-align:left}'
                'th{background:#eef1f5;color:#5a6270;font-weight:400;text-align:center}'
                'tr:nth-child(2) td{font-weight:700}</style><table><tr><th></th>'
                + ''.join(f'<th>{chr(64 + c)}</th>' for c in columns) + '</tr>'
                + ''.join(f'<tr><th>{n}</th>' + ''.join(f'<td class="c{c}">{row[c - 1]}</td>' for c in columns) + '</tr>'
                          for n, row in enumerate(rows, 1)) + '</table>')
        target = Path(self.tmp) / 'sheet.html'
        target.write_text(page, 'utf8')
        self.step_shot({'id': s['id'], 'path': f'file://{target}', 'ready': 'table', 'crop': ['table'], 'full': False,
                        'highlight': [f'.c{c}' for c in s['mark']]})

    def step_paper(self, s):
        """Picture of pages of a printed report, side by side. Marks: form fields by name, or a whole page."""
        sid = s['id']
        if self.only and sid not in self.only:
            return
        self.at(0)
        self.env['ir.config_parameter'].set_param('report.url', f'http://127.0.0.1:{self.port}')
        self.start_browser()  # the layout of the report is read from the server
        self.env.cr.commit()
        content, _type = self.env['ir.actions.report'].with_user(self.user)._render_qweb_pdf(
            s['report'], [self.ids[s['record']]])
        source = Path(self.tmp) / f'{sid}.pdf'
        source.write_bytes(content)
        dpi, gap = 120, 24
        images, marks, left = [], [], gap
        reader = odoo.tools.pdf.PdfFileReader(io.BytesIO(content), strict=False)
        for number in s['pages']:
            subprocess.run(['swift', str(HERE / 'lib' / 'render.swift'), str(source), str(number), str(dpi),
                            str(source.with_suffix('.png'))], check=True)
            image = Image.open(source.with_suffix('.png')).convert('RGB')
            page, unit = reader.getPage(number - 1), dpi / 72
            top = float(page['/MediaBox'][3])
            for note in page.get('/Annots') or []:
                note = note.getObject()
                if any(str(note.get('/T', '')).endswith(name) for name in s.get('highlight_fields', [])):
                    x, y, r, b = (float(v) for v in note['/Rect'])
                    marks.append({'x': left + x * unit, 'y': gap + (top - b) * unit,
                                  'r': left + r * unit, 'b': gap + (top - y) * unit})
            if number == s.get('highlight_page'):
                marks.append({'x': left, 'y': gap, 'r': left + image.width, 'b': gap + image.height})
            images.append((image, left))
            left += image.width + gap
        sheet = Image.new('RGB', (left, max(i.height for i, _x in images) + 2 * gap), '#d5dae1')
        for image, x in images:
            sheet.paste(image, (x, gap))
        raw = Path(self.tmp) / f'{sid}.sheet.png'
        sheet.save(raw)
        marks = [{k: v / mark.SCALE for k, v in m.items()} for m in marks]
        self.result[sid] = store(raw, {'marks': marks, 'numbered': False}, sid, self.lang, self.check)

    # -- run -----------------------------------------------------------------------------------------
    def run(self, keep=False, reuse=False):
        stay_local()
        base, data = f"docdemo_base_{self.story['base']}_{self.lang}", os.environ['DEMO_DATA']
        store, memory = Path(data) / 'filestore', Path(data) / f'{self.db}.json'
        if reuse:
            self.ids, self.models = json.loads(memory.read_text())
            self.story['steps'] = [step for step in self.story['steps'] if set(step) & {'shot', 'paper', 'sheet'}]
        else:
            subprocess.run(['dropdb', '--if-exists', self.db], check=True, stderr=subprocess.DEVNULL)
            subprocess.run(['createdb', '-T', base, self.db], check=True)
            shutil.rmtree(store / self.db, ignore_errors=True)
            subprocess.run(['cp', '-cR', str(store / base), str(store / self.db)], check=True)
        odoo.tools.config.parse_config([
            '-d', self.db, '--db-filter', f'^{self.db}$', '-D', data, '--db_host', os.environ['PGHOST'],
            '--db_port', os.environ['PGPORT'], '-r', os.environ['PGUSER'], '--http-interface', '127.0.0.1',
            '--http-port', str(self.port), '--max-cron-threads', '0', '--log-level', 'error'])
        clock.install(self.today)
        self.browser = self.server = None
        try:
            with tempfile.TemporaryDirectory() as self.tmp:
                odoo.service.server.load_server_wide_modules()
                registry = odoo.modules.registry.Registry(self.db)
                with registry.cursor() as cr:
                    self.env = api.Environment(cr, SUPERUSER_ID, {'lang': self.conf['code'], 'tz': self.conf['tz']})
                    if reuse:
                        self.user = self.env.ref('base.user_admin')
                    else:
                        self.build_world()
                    self.at(0)
                    for step in self.story['steps']:
                        (kind, arg), = step.items()
                        try:
                            getattr(self, f'step_{kind}')(arg)
                        except Exception as e:  # noqa: BLE001  report it and go on with the rest
                            cr.rollback()
                            self.env.invalidate_all()
                            name = isinstance(arg, dict) and (arg.get('id') or arg.get('key')) or kind
                            self.result[f'{kind} {name}'] = f'FAILED {type(e).__name__}: {str(e)[:300]}'
                    cr.commit()
                if self.browser:
                    self.browser.close()
                    self.server.httpd.shutdown()
        finally:
            if self.browser and self.browser.proc.poll() is None:
                self.browser.proc.kill()
            odoo.sql_db.close_all()
            if keep:
                memory.write_text(json.dumps([self.ids, self.models]))
            else:
                subprocess.run(['dropdb', '--if-exists', self.db], check=False)
                shutil.rmtree(store / self.db, ignore_errors=True)


if __name__ == '__main__':
    if sys.argv[1:] == ['marks']:
        sys.exit(redraw_marks())
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('story')
    parser.add_argument('lang', choices=LANGS)
    parser.add_argument('--only', help='take only these pictures (comma separated ids)')
    parser.add_argument('--check', action='store_true', help='compare only, write nothing')
    parser.add_argument('--keep', action='store_true', help='keep the database for a look around')
    parser.add_argument('--reuse', action='store_true', help='only take pictures, in the database that --keep left')
    parser.add_argument('--port', type=int, help='another port, to run two stories at the same time')
    args = parser.parse_args()
    story = Story(args.story, args.lang, only=args.only and args.only.split(','), check=args.check,
                  port=args.port or 18200 + LANGS.index(args.lang))
    story.run(keep=args.keep or args.reuse, reuse=args.reuse)
    for sid, state in story.result.items():
        print(f'{args.lang} {state:8} {sid}')
    sys.exit(any(state.startswith('FAILED') for state in story.result.values()))
