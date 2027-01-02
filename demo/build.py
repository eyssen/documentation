#!/usr/bin/env python3
"""Rebuild one story in one language and take its pictures.

    demo/run.sh <story> <lang> [--only id,id] [--check] [--keep]

The story file is played from top to bottom in a fresh copy of the base database: every data step,
UI step and picture happens in the order in which it is written there. See demo/README.md.
"""
import argparse
import base64
import ast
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
import threading
import traceback
import uuid
import unicodedata
import zoneinfo
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent
OWL = os.environ['OWL_SOURCE']
sys.path[:0] = [OWL, str(HERE / 'lib')]

# Several stories run at the same time: queries of one process only, or the shared memory of the computer runs out.
os.environ.setdefault('PGOPTIONS', '-c max_parallel_workers_per_gather=0 -c max_parallel_maintenance_workers=0')
os.environ['GAM_SECRET_KEY'] = base64.urlsafe_b64encode(os.urandom(32)).decode()  # thrown away with the test database

import markupsafe  # noqa: E402
import openpyxl  # noqa: E402
import yaml  # noqa: E402
import odoo  # noqa: E402
from odoo import SUPERUSER_ID, Command, api, fields  # noqa: E402
from odoo.tools import SQL  # noqa: E402
import chromium  # noqa: E402
import clock  # noqa: E402
import drawings  # noqa: E402
import mark  # noqa: E402
import paper  # noqa: E402
import zpl  # noqa: E402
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
ACTIONS = {  # the menu in which a record opens when the step names no other
    'sale.order': 'sale.action_quotations_with_onboarding',
    'account.move': 'account.action_move_out_invoice_type',
    'purchase.order': 'purchase.purchase_form_action',
    'product.template': 'sale.product_template_action',
    'account.tax': 'account.action_tax_form',
    'account.journal': 'account.action_account_journal_form',
    'account.payment.term': 'account.action_payment_term_form',
    'account.fiscal.position': 'account.action_account_fiscal_position_form',
    'account.account': 'account.action_account_form',
    'crm.lead': 'crm.crm_lead_action_pipeline',
    'crm.team': 'sales_team.crm_team_action_config',
    'hr.expense': 'hr_expense.hr_expense_actions_my_all',
    'hr.expense.sheet': 'hr_expense.action_hr_expense_sheet_my_all',
    'project.task': 'project.action_view_all_task',
}
ROUND = {'USD': 1, 'EUR': 1, 'HUF': 400, 'RON': 5}  # what a round example sum is multiplied with
PASSWORD = 'demo-demo'  # test databases on this computer only; long enough for auth_password_policy


def stay_local():
    """Nothing may leave this computer: no emails, no calls to outside services."""
    connect = socket.socket.connect

    def only_local(self, address):
        if self.family != socket.AF_UNIX and address[0] not in ('127.0.0.1', '::1', 'localhost'):
            raise ConnectionRefusedError(f'The demo stays local, no connection to {address[0]}')
        return connect(self, address)
    socket.socket.connect = only_local

    look_up = socket.getaddrinfo

    def no_lookup(host, port, *args, **kwargs):  # fictional hosts look public, but nothing can connect to them
        if str(host).endswith(('.example.com', '.example')):
            return [(socket.AF_INET, socket.SOCK_STREAM, 6, '', ('93.184.215.14', port or 0))]
        return look_up(host, port, *args, **kwargs)
    socket.getaddrinfo = no_lookup


def keep_modules(registry):
    """Saving a label design upgrades its module, which would reload the program in the middle of the story."""
    if 'product.label' in registry:
        registry['ir.module.module'].button_immediate_upgrade = lambda self: None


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


def note_areas(areas, marks, raw, sid, lang):
    """Keep what the reader can point at in the picture; `demo/areas.py` puts it into the theme."""
    with Image.open(raw) as picture:
        width, height = picture.size

    def place(name, box, gap=0):
        x, y = max(0, (box['x'] - gap) * mark.SCALE), max(0, (box['y'] - gap) * mark.SCALE)
        r, b = min(width, (box['r'] + gap) * mark.SCALE), min(height, (box['b'] + gap) * mark.SCALE)
        return [name, *(round(100 * v / whole, 2) for v, whole in ((x, width), (y, height), (r - x, width), (b - y, height)))]

    def apart(a, b):
        return a[1] + a[3] <= b[1] or b[1] + b[3] <= a[1] or a[2] + a[4] <= b[2] or b[2] + b[4] <= a[2]
    found = [place(name, box, mark.GAP) for name, box in zip(areas['marked'], marks) if name]
    for other in areas['others']:
        spot = place(other['text'], other)
        if len(found) < 3 and all(apart(spot, one) and spot[0] != one[0] for one in found):
            found.append(spot)
    target = Path(os.environ['DEMO_DATA']) / 'areas' / f'{sid}.{lang}.json'
    target.parent.mkdir(exist_ok=True)
    target.write_text(json.dumps([width, height, found, [n is None for n in areas['marked']].count(True)], ensure_ascii=False))


def redraw_marks():
    for clean in sorted((Path(os.environ['DEMO_DATA']) / 'clean').glob('*.png')):
        sid, lang = clean.stem.rsplit('.', 1)
        print(lang, store(clean, json.loads(clean.with_suffix('.json').read_text()), sid, lang), sid)


def first_pictures():
    """Ids of the first picture of every page. They show the whole window with the menu, the others are cropped."""
    found = (re.search(r'^ *\.\. screenshot:: (\S+)', page.read_text('utf8'), re.M)
             for page in (DOCS / 'content').rglob('*.rst'))
    return {match[1] for match in found if match}


def free_port():
    """Several stories may run at the same time."""
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', 0))
        return probe.getsockname()[1]


class Browser:
    def __init__(self, conf):
        self.proc = subprocess.Popen(['node', str(HERE / 'lib' / 'browser.cjs'), json.dumps(conf)],
                                     stdin=subprocess.PIPE, stdout=subprocess.PIPE, text=True, env=chromium.environment())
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
        # `country: hu` is a page about one country: its company and partners in every language, only the screen is translated.
        self.place = self.story.get('country', lang)
        self.conf = {**self.world['langs'][self.place], 'code': self.world['langs'][lang]['code']}
        self.db = f'docdemo_{name}_{lang}'
        self.today = datetime.datetime.fromisoformat(self.world['story_date']).replace(hour=self.conf['hour'])
        self.today += datetime.timedelta(hours=self.story.get('later', 0))  # the pictures are taken at 10 in the morning, or later
        self.ids, self.models, self.result = {}, {}, {}
        self.first = first_pictures()

    # -- values --------------------------------------------------------------------------------------
    def value(self, val):
        """@key -> id, @xml:module.name -> id, {en: .., hu: ..} -> this language, lists of dicts -> lines."""
        if isinstance(val, str) and val.startswith('@xml:'):
            return self.env.ref(val[5:]).id
        if isinstance(val, str) and val.startswith('@'):
            key, _, name = val[1:].partition('.')
            if not name:
                return self.ids[key]
            value = self.env[self.models[key]].browse(self.ids[key])[name]
            return value.id if isinstance(value, odoo.models.BaseModel) and len(value) < 2 else value
        if isinstance(val, dict) and set(val) == set(LANGS):
            return self.value(val[self.lang])
        if isinstance(val, dict) and set(val) == {'day'}:
            return self.today + datetime.timedelta(days=val['day'])
        if isinstance(val, dict) and set(val) == {'day', 'hour'}:  # a local time: {day: -1, hour: "8:02"}
            hour, minute = map(int, val['hour'].split(':')) if isinstance(val['hour'], str) else (val['hour'], 0)
            day = datetime.date.fromisoformat(val['day']) if isinstance(val['day'], str) else self.today + datetime.timedelta(days=val['day'])
            local = datetime.datetime.combine(day, datetime.time(hour, minute))
            return local.replace(tzinfo=zoneinfo.ZoneInfo(self.conf['tz'])).astimezone(datetime.timezone.utc).replace(tzinfo=None)
        if isinstance(val, dict) and set(val) == {'amount'}:
            return val['amount'][self.conf['currency']]
        if isinstance(val, dict) and set(val) == {'round'}:  # a round sum, the same example in every currency
            return val['round'] * ROUND[self.conf['currency']]
        if isinstance(val, dict) and set(val) == {'money'}:  # what so many of these products cost with tax: [desk, 1, chair, 4]
            total = 0
            for key, count in zip(val['money'][::2], val['money'][1::2]):
                product = self.env['product.product'].browse(self.ids[key])
                total += product.taxes_id.compute_all(product.lst_price, quantity=count, product=product)['total_included']
            return odoo.tools.format_amount(self.env, total, self.env.company.currency_id)
        if isinstance(val, dict) and set(val) == {'pdf'}:
            spec = val['pdf']
            return paper.make_pdf(self.value(spec['title']), [self.value(line) for line in spec.get('lines', [])],
                                  [(self.value(label), name) for label, name in spec.get('fields', [])])
        if isinstance(val, dict) and set(val) == {'analytic'}:  # everything on one analytic account
            return {str(self.value(val['analytic'])): 100}
        if isinstance(val, dict) and set(val) == {'raw'}:  # lists and dicts as they are, only the texts in this language
            def plain(v):
                if isinstance(v, list):
                    return [plain(x) for x in v]
                if isinstance(v, dict) and set(v) in ({'money'}, {'join'}):
                    return self.value(v)
                return {k: plain(x) for k, x in v.items()} if isinstance(v, dict) and set(v) != set(LANGS) else self.value(v)
            return plain(val['raw'])
        if isinstance(val, dict) and set(val) == {'replace'}:  # lines instead of the ones that are there
            return [Command.clear(), *self.value(val['replace'])]
        if isinstance(val, dict) and set(val) == {'join'}:  # one text made of several values
            return ''.join(str(self.value(part)) for part in val['join'])
        if isinstance(val, dict) and set(val) == {'ref'}:  # fields that name a record of any model
            return f"{self.models[val['ref']]},{self.ids[val['ref']]}"
        if isinstance(val, dict) and set(val) == {'split'}:  # shares on several analytic accounts
            return {str(self.ids[key]): share for key, share in val['split']}
        if isinstance(val, dict) and set(val) == {'image'}:
            return drawings.product_image(val['image'])
        if isinstance(val, dict) and set(val) == {'logo'}:
            return drawings.wordmark(self.value(val['logo']))
        if isinstance(val, dict) and set(val) == {'label'}:  # what a field is called in this language
            model, name = val['label']
            return self.env[model].with_context(lang=self.conf['code']).fields_get([name])[name]['string']
        if isinstance(val, dict) and set(val) == {'date_text'}:  # a date as it is typed in this language
            return datetime.date.fromisoformat(val['date_text']).strftime(self.env['res.lang']._get_data(code=self.conf['code']).date_format)
        if val == {'own_address': True}:  # where this test server answers
            return f'http://127.0.0.1:{self.port}'
        if isinstance(val, dict) and set(val) == {'till_log'}:  # log files of a Hungarian cash register, one for each fiscal day
            return [self.till_log(number) for number in val['till_log']]
        if isinstance(val, dict) and set(val) == {'xlsx'}:
            return self.sheet_file(val['xlsx'])
        if isinstance(val, dict) and set(val) == {'csv', 'name'}:
            target = os.path.join(self.tmp, val['name'])
            Path(target).write_text(''.join(';'.join(str(self.value(cell)) for cell in row) + '\n' for row in val['csv']))
            return target
        if isinstance(val, dict) and set(val) == {'data'}:  # the content of a file made by another value form, for a binary field
            return base64.b64encode(Path(self.value(val['data'])).read_bytes())
        if isinstance(val, dict) and set(val) == {'search'}:
            model, domain = val['search']
            return self.env[model].search([tuple(self.value(v) for v in term) if isinstance(term, list) else term
                                           for term in domain], limit=1).id
        if isinstance(val, dict) and set(val) == {'field'}:
            key, name = val['field']
            value = (self.env.ref(key[5:]) if key.startswith('@xml:') else self.env[self.models[key]].browse(self.ids[key]))[name]
            if isinstance(value, odoo.models.BaseModel):
                return value.id if len(value) < 2 and not name.endswith('_ids') else [Command.set(value.ids)]
            return value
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

    def keep_accounts(self, company):
        """What the chart of accounts of a company brings along."""
        env = self.env
        category = env['product.category'].search([], limit=1).with_company(company)
        for key, record in {
                'company': company, 'sale_tax': company.account_sale_tax_id, 'purchase_tax': company.account_purchase_tax_id,
                'income': category.property_account_income_categ_id, 'expense': category.property_account_expense_categ_id,
                **{kind: env['account.journal'].search([('type', '=', kind), ('company_id', '=', company.id)], limit=1)
                   for kind in ('bank', 'cash', 'sale', 'purchase', 'general')}}.items():
            self.keep(key, record)

    def step_land(self, s):
        """A company in another country; the pictures after it are taken there."""
        country = self.env.ref('base.' + s['country'])
        country.currency_id.active = True
        company = self.env['res.company'].create({
            'name': s['name'], 'country_id': country.id, 'currency_id': country.currency_id.id,
            'email': self.world['company_email'], 'logo': self.env.ref('base.main_company').logo,
            'external_report_layout_id': self.env.ref('web.external_layout_standard').id,
            'iap_enrich_auto_done': True, **{k: self.value(v) for k, v in s.get('values', {}).items()}})
        # Only this company, so that the web client cannot stay in the one before it.
        self.user.write({'company_ids': [Command.set(company.ids)], 'company_id': company.id})
        self.env = self.env(context=dict(self.env.context, allowed_company_ids=company.ids))
        self.env['account.chart.template'].try_loading(s.get('chart', s['country']), company, install_demo=False)
        company = company.with_env(self.env)
        self.keep_accounts(company)
        self.keep(s['key'], company)

    # -- the world -----------------------------------------------------------------------------------
    def build_world(self):
        env, conf, lang, place, world = self.env, self.conf, self.lang, self.place, self.world
        self.at(-60)
        country = env.ref('base.' + conf['country'])
        currency = env['res.currency'].with_context(active_test=False).search([('name', '=', conf['currency'])])
        currency.active = True
        company = env.ref('base.main_company')
        vals = dict(world['company'][place])
        state = vals.pop('state', None)
        company.write({**vals, 'country_id': country.id, 'state_id': env.ref(state).id if state else False,
                       'currency_id': currency.id, 'email': world['company_email'], 'phone': False,
                       'website': 'https://eyssen.example',
                       'logo': base64.b64encode((Path(OWL) / world['company_logo']).read_bytes()),
                       'iap_enrich_auto_done': True})  # no lookup of the company at an online service
        env['account.chart.template'].try_loading(conf['chart'], company, install_demo=False)
        if self.story.get('country') == 'hu' and 'l10n_hu_invoicing' in company._fields:  # a page about Hungary
            company.l10n_hu_invoicing = True
        # The cash journal has a currency of its own, so without one the bank would not be proposed for payments.
        env['account.journal'].search([('type', '=', 'bank')]).write({'currency_id': currency.id})
        if tax := dict(world['sales_tax'].get(place, {})):
            group = tax.pop('group')
            (company.account_sale_tax_id + company.account_purchase_tax_id).write({**tax, 'invoice_label': tax['name']})
            company.account_sale_tax_id.tax_group_id.name = group
        env['product.pricelist'].with_context(active_test=False).search([]).write({'currency_id': currency.id})
        user = env.ref('base.user_admin')
        user.write({'name': world['user'][place], 'lang': conf['code'], 'tz': conf['tz'], 'password': PASSWORD,
                    'email': 'sales@eyssen.example', 'signature': False, 'color_scheme': 'light'})
        self.keep_accounts(company)
        if 'stock.warehouse' in env:
            env['stock.warehouse'].search([]).write({'name': vals['name']})
        if 'hr.employee' in env:
            employee = user.employee_id or env['hr.employee'].create({'user_id': user.id, 'name': user.name})
            employee.name = user.name
            self.keep('me', employee)
        # The colour of an avatar depends on the creation date, which comes from the base database.
        env.flush_all()
        env.cr.execute("UPDATE res_users SET create_date = %s WHERE id = %s", (self.today, user.id))
        env.cr.execute("UPDATE res_partner SET create_date = %s WHERE id = %s", (self.today, user.partner_id.id))
        if 'hr.employee' in env:
            env.cr.execute("UPDATE hr_employee SET create_date = %s WHERE id = %s", (self.today, employee.id))
        env.invalidate_all()
        env['ir.cron'].search([]).write({'active': False})
        env['ir.mail_server'].search([]).write({'active': False})
        env['ir.config_parameter'].set_param('iap.endpoint', 'http://127.0.0.1:9')
        # Shown in links and texts instead of the address of the local server.
        env['ir.config_parameter'].set_param('web.base.url', 'https://erp.eyssen.example')
        env['ir.config_parameter'].set_param('web.base.url.freeze', 'True')
        if 'website' in env:
            # Only one language, so that the pages of the site can be edited in it.
            language = env['res.lang'].search([('code', '=', conf['code'])])
            env['website'].search([]).write({'name': vals['name'], 'logo': company.logo, 'default_lang_id': language.id,
                                             'language_ids': [Command.set(language.ids)]})
            address = f"{vals['street']}, {vals['city']}"
            for old, new in {'3575 Fake Buena Vista Avenue': address, 'info@yourcompany.example.com': world['company_email'],
                             'info@yourcompany.com': world['company_email'], 'info@sucompañía.example.com': world['company_email'],
                             'info@sucompañía.com': world['company_email'], '+1 555-555-5556': conf['phone'],
                             'tel:+1 (650) 555-0111': 'tel:' + conf['phone'], '+1 (650) 555-0111': conf['phone']}.items():
                env.cr.execute("UPDATE ir_ui_view SET arch_db = replace(arch_db::text, %s, %s)::jsonb WHERE arch_db::text LIKE %s",
                               (old, new, f'%{old}%'))
        # Reports that are database views count from the clock of the database server, not from the day of the story.
        env.cr.execute(r"SELECT viewname, definition FROM pg_views WHERE schemaname = 'public' AND definition ~ '(now\(\)|CURRENT_DATE)'")
        for name, definition in env.cr.fetchall():
            definition = definition.replace('now()', f"'{self.today}+00'::timestamptz").replace('CURRENT_DATE', f"'{self.today.date()}'::date")
            env.cr.execute(SQL('CREATE OR REPLACE VIEW %s AS %s', SQL.identifier(name), SQL(definition.replace('%', '%%'))))
        company.partner_id.lang = conf['code']
        env.ref('base.public_user').with_context(active_test=False).lang = conf['code']  # pages without a login, such as the kiosk
        self.user = user

        def partner(key, spec, parent=None):
            record = env['res.partner'].create({
                'name': spec['name'][place], 'is_company': spec.get('company', False), 'lang': conf['code'],
                'parent_id': parent.id if parent else False, 'type': spec.get('type', 'contact'),
                'country_id': country.id, 'state_id': env.ref(conf['state']).id if 'state' in conf else False,
                'email': spec.get('email', False),
                'is_customer': not spec.get('supplier', False), 'is_supplier': spec.get('supplier', False),
                **{f: spec[f][place] for f in ('street', 'city', 'zip') if f in spec}})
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

    def step_delete(self, s):
        self.env[self.models[s['key']]].browse(self.ids[s['key']]).unlink()

    def step_clicks(self, s):
        """Clicks on a tracked link, spread over the last days and a few countries."""
        countries = [self.env.ref(f'base.{code}').id for code in ('us', 'es', 'hu', 'ro', 'at', 'mx')]
        for i in range(s['count']):
            click = self.env['link.tracker.click'].create({'link_id': self.ids[s['link']], 'ip': f'192.0.2.{i % 250 + 1}',
                                                           'country_id': countries[i * i % 7 % len(countries)]})
            moment = self.at(-(i * i * 3 % s['days']))
            self.env.cr.execute('UPDATE link_tracker_click SET create_date = %s WHERE id = %s', (moment, click.id))
        self.env.invalidate_all()

    def step_outbox(self, s):
        """Events for Google and Meta as the queue shows them; nothing is sent. Rows: provider, event, state, attempts, day."""
        for i, (provider, name, state, attempts, day) in enumerate(s['rows'], 1):
            moment = self.at(day)
            row = self.env['website.tracking.outbox'].create({
                'provider': provider, 'event_name': name, 'event_id': f'evt-{i:04}', 'state': state, 'attempts': attempts, 'payload': '{}',
                'website_id': self.env['website'].search([], limit=1).id, **({'sent_date': moment} if state == 'sent' else {})})
            self.env.cr.execute('UPDATE website_tracking_outbox SET create_date = %s WHERE id = %s', (moment, row.id))
        self.env.invalidate_all()

    def step_ship(self, s):
        """Put a delivery method with its price on an order, as the pop-up of the order does."""
        self.env.invalidate_all()
        order = self.env['sale.order'].browse(self.ids[s['order']])
        carrier = self.env['delivery.carrier'].browse(self.ids[s['carrier']])
        price = carrier.fixed_price if carrier.delivery_type not in ('fixed', 'base_on_rule') else carrier.rate_shipment(order)['price']
        order.set_delivery_line(carrier, price)

    def step_done(self, s):
        """A finished delivery of a carrier with a connection: written down as sent, the carrier is never called."""
        moment = self.at(s.get('at'))
        self.env.invalidate_all()
        picking = self.env['stock.picking'].browse(self.ids[s['record']])
        carrier, picking.carrier_id = picking.carrier_id, False
        picking.with_context(skip_backorder=True).button_validate()
        picking.write({'carrier_id': carrier.id, 'carrier_tracking_ref': s['tracking'], 'date_done': moment})

    def step_checker(self, s):
        """The note that the cash-on-delivery check leaves at a customer; the service itself is not asked."""
        partner = self.env['res.partner'].browse(self.ids[s['partner']])
        self.env['utanvetellenor.api']._log_to_partner(partner, self.env.company, 200, {
            'raw': {'result': {'good': 1, 'bad': 4, 'reputation': -0.6}}, 'blocked': True, 'reason': 'reputation'})

    def step_layers(self, s):
        """Date the valuation layers of transfers and counts like their moves; the others get the day of `at`."""
        self.env.flush_all()
        self.env.cr.execute("""UPDATE stock_valuation_layer l SET create_date = m.date FROM stock_move m
                               WHERE m.id = l.stock_move_id AND l.stock_landed_cost_id IS NULL""" if s.get('landed') else
                            """UPDATE stock_valuation_layer l SET create_date = m.date FROM stock_move m WHERE m.id = l.stock_move_id""")
        self.env.cr.execute('UPDATE stock_valuation_layer SET create_date = %s WHERE create_date > %s',
                            (self.at(s.get('at')), self.today + datetime.timedelta(days=1)))
        self.env.invalidate_all()

    def step_snapshot(self, s):
        """The value of the stock at the end of a day, saved for comparing."""
        moment = self.at(s['at']).replace(hour=23, minute=59, second=59)
        self.env['stock.valuation.at.date.wizard'].with_user(self.user).create({'date': moment}).action_save_snapshot()
        self.keep(s['key'], self.env['stock.valuation.snapshot'].search([], order='id desc', limit=1))

    def step_negative(self, s):
        """A valuation entry that takes the worth of a product below zero, as wrong corrections do."""
        self.at(s['at'])
        value = self.value(s['value'])
        self.env['stock.valuation.layer'].create({
            'product_id': self.ids[s['product']], 'quantity': s['quantity'], 'value': value, 'unit_cost': value / s['quantity'],
            'company_id': self.env.company.id})

    def step_lots(self, s):
        """A receipt of a product valued by lots: [lot, quantity, price as a round sum], one purchase for each price."""
        for lot, quantity, price in s['lots']:
            self.step_purchase({'key': f'{lot}_po', 'partner': s['partner'], 'at': s['at'] - 1, 'lines': [[s['product'], quantity, price]], 'then': 'button_confirm'})
            self.at(s['at'])
            picking = self.env['purchase.order'].browse(self.ids[f'{lot}_po']).picking_ids
            picking.move_ids.move_line_ids.unlink()
            picking.move_ids.move_line_ids = [Command.create({
                'product_id': self.ids[s['product']], 'lot_id': self.ids[lot], 'quantity': quantity, 'picking_id': picking.id})]
            picking.move_ids.picked = True
            picking.with_context(skip_backorder=True).button_validate()

    def step_counted(self, s):
        """A counted quantity that is not applied yet: {quant, quantity}."""
        quant = self.env['stock.quant'].with_user(self.user).with_context(inventory_mode=True).browse(self.ids[s['quant']])
        quant.inventory_quantity = s['quantity']

    def step_packed(self, s):
        """Goods that lie in a package: {package, product, quantity, location}."""
        self.env['stock.quant'].with_user(self.user).with_context(inventory_mode=True).create({
            'product_id': self.ids[s['product']], 'inventory_quantity': s['quantity'], 'location_id': self.ids[s['location']],
            'package_id': self.ids[s['package']]}).action_apply_inventory()

    def step_analytic(self, s):
        """All lines of an order go to one analytic account."""
        order = self.env[self.models[s['order']]].browse(self.ids[s['order']])
        order.order_line.analytic_distribution = {str(self.ids[s['account']]): 100}

    def step_language(self, s):
        """A second language, for the program and the website: {en: es_ES, hu: en_US, ...}."""
        code = self.value(s)
        lang = self.env['res.lang'].with_context(active_test=False).search([('code', '=', code)])
        self.env['base.language.install'].create({'lang_ids': [(6, 0, lang.ids)]}).lang_install()
        self.keep('second_lang', lang)
        if 'website' in self.env:
            self.env['website'].search([]).write({'language_ids': [(4, lang.id)]})

    def step_record(self, s):
        self.at(s.get('at'))
        def plain(value):
            return [plain(v) for v in value] if isinstance(value, list) else self.value(value)
        context = {k: plain(v) for k, v in s.get('context', {}).items()}
        vals = {k: self.value(v) for k, v in s['values'].items()}
        if s['model'] in ('res.users', 'res.partner'):
            vals.setdefault('lang', self.conf['code'])
        model = self.env[s['model']].sudo() if s.get('sudo') else self.env[s['model']].with_user(self.user)
        record = model.with_context(**context).create(vals)
        self.keep(s['key'], record)
        for method in s.get('then', []):
            getattr(record, method)()

    def step_created(self, s):
        """The day on which a record was made, for reports by creation date, and with `by` the user who made it."""
        record = self.env[self.models[s['key']]].browse(self.ids[s['key']])
        if 'by' in s:
            self.env.cr.execute(SQL('UPDATE %s SET create_uid = %s WHERE id = %s', SQL.identifier(record._table), self.ids[s['by']], record.id))
        self.env.cr.execute(SQL('UPDATE %s SET create_date = %s WHERE id = %s', SQL.identifier(record._table), self.at(s['at']), record.id))
        self.env.invalidate_all()

    def step_values_for(self, s):
        """The same values for several product attributes, kept as <attribute>_1, _2..."""
        for key in s['attributes']:
            for number, name in enumerate(s['names'], 1):
                self.keep(f'{key}_{number}', self.env['product.attribute.value'].create({
                    'attribute_id': self.ids[key], 'name': self.value(name), 'color': number,
                    'html_color': s['colors'][number - 1] if 'colors' in s else False}))

    def step_find(self, s):
        """Name a record that Odoo made itself: the newest one behind a field, or the first one of a search."""
        self.env.invalidate_all()
        if 'field' in s:
            key, name = s['field']
            records = self.env[self.models[key]].browse(self.ids[key]).mapped(name)
            self.keep(s['key'], records.sorted('id')[-1])
        else:
            domain = [tuple(self.value(v) for v in term) if isinstance(term, list) else term for term in s['domain']]
            model = self.env[s['model']].with_context(active_test=not s.get('archived'))
            self.keep(s['key'], model.search(domain, order=s.get('order'), limit=1).with_context({}))
            if s.get('all'):  # every record that fits, for a write
                self.ids[s['key']] = self.env[s['model']].search(domain, order=s.get('order')).ids

    def step_lead(self, s):
        """A lead or an opportunity. `revenue` is in USD, `won` and `lost` are the day on which it was closed."""
        self.at(s['at'])
        rate = {'USD': 1, 'HUF': 350, 'EUR': 0.9, 'RON': 4.5}[self.conf['currency']]
        partner = self.env['res.partner'].browse(self.ids[s['partner']]) if s.get('partner') else self.env['res.partner']
        values = {'name': self.value(s['name']), 'type': s.get('type', 'opportunity'), 'partner_id': partner.id,
                  'user_id': self.user.id,
                  'date_deadline': (self.today + datetime.timedelta(days=s.get('won', s.get('lost', 30)))).date(),
                  'expected_revenue': round(s.get('revenue', 0) * rate / 100) * 100,
                  **({'stage_id': self.env.ref(f"crm.stage_lead{s['stage']}").id} if s.get('stage') else {}),
                  **{k: self.value(v) for k, v in s.get('values', {}).items()}}
        lead = self.env['crm.lead'].with_user(self.user).with_context(mail_create_nosubscribe=True).create(values)
        if s.get('key'):
            self.keep(s['key'], lead)
        if 'won' in s:
            self.at(s['won'])
            lead.action_set_won()
        if 'lost' in s:
            self.at(s['lost'])
            lead.action_set_lost(lost_reason_id=self.env.ref(f"crm.lost_reason_{s.get('reason', 1)}").id)

    def step_call(self, s):
        """What a scheduled job or a screen without a form would have done by now. `as_user`: with the rights of the user."""
        if 'at' in s:
            self.at(s['at'])
        self.env.cr.commit()
        def plain(val):
            val = [plain(v) for v in val] if isinstance(val, list) else self.value(val)
            return odoo.fields.Datetime.to_string(val) if isinstance(val, datetime.datetime) else val
        records = self.env[self.models[s['key']]].browse(self.ids[s['key']]) if 'key' in s else self.env[s['model']]
        records = records.with_user(self.user) if s.get('as_user') else records.sudo()
        getattr(records, s['method'])(*plain(s.get('args', [])))

    def step_activity(self, s):
        self.at(s.get('at'))
        record = self.env[self.models[s['record']]].with_user(self.user).browse(self.ids[s['record']])
        due = (self.today + datetime.timedelta(days=s['due'])).date()
        self.keep(s.get('key', 'activity'), record.activity_schedule(
            s['type'], due, summary=self.value(s.get('summary', '')), user_id=self.user.id))

    def step_message(self, s):
        """A message in the chatter: a text, or a note made from a template."""
        self.at(s.get('at'))
        record = self.env[self.models[s['record']]].browse(self.ids[s['record']])
        author = self.ids[s['author']] if s.get('author') else self.user.partner_id.id
        if s.get('template'):
            record.message_post_with_source(s['template'], render_values={k: v if isinstance(v, list) else self.value(v) for k, v in s["values"].items()},
                                            subtype_xmlid='mail.mt_note')
        else:
            record.with_context(mail_notify_force_send=False).message_post(
                body=markupsafe.Markup(self.value(s['text'])), author_id=author, email_from=s.get('email'),
                message_type=s.get('kind', 'comment'), subtype_xmlid='mail.mt_note' if s.get('note') else 'mail.mt_comment', notify_author=False)

    def step_chat(self, s):
        """A live chat conversation: `lines` of [visitor|agent, text], and the visitor's rating at the end."""
        start = self.at(s.get('at'))
        if 'hour' in s:
            hour, minute = map(int, str(s['hour']).split(':'))
            start = start.replace(hour=hour, minute=minute)
        now = start
        visitor, agent = self.value(s['visitor']), self.env['res.partner'].browse(self.ids[s['agent']])
        guest = self.env['mail.guest'].create({'name': visitor})
        chat = self.env['discuss.channel'].create({
            'name': f'{visitor} {agent.name}', 'channel_type': 'livechat', 'livechat_channel_id': self.ids[s['channel']],
            'livechat_operator_id': agent.id, 'anonymous_name': visitor, 'livechat_active': s.get('open', False),
            'channel_member_ids': [(0, 0, {'partner_id': agent.id}), (0, 0, {'guest_id': guest.id})]})
        self.env.cr.flush()
        messages = self.env['mail.message']
        for who, text in s['lines']:
            now += datetime.timedelta(seconds=s.get('pace', 50))
            message = chat.with_context(mail_create_nosubscribe=True).message_post(
                body=self.value(text), author_id=agent.id if who == 'agent' else False, email_from=False,
                message_type='comment', subtype_xmlid='mail.mt_comment')
            message.write({'date': now, **({'author_guest_id': guest.id, 'author_id': False} if who == 'visitor' else {})})
            messages += message
        self.env.flush_all()
        self.env.cr.execute('UPDATE discuss_channel SET create_date = %s, last_interest_dt = %s WHERE id = %s', (start, now, chat.id))
        self.env.invalidate_all()
        if 'rating' in s:
            rating = self.env['rating.rating'].create({
                'rating': s['rating'], 'consumed': True, 'feedback': self.value(s.get('feedback', '')), 'is_internal': False,
                'res_id': chat.id, 'res_model_id': self.env['ir.model']._get_id('discuss.channel'), 'rated_partner_id': agent.id})
            self.env.flush_all()
            self.env.cr.execute('UPDATE rating_rating SET create_date = %s, write_date = %s WHERE id = %s', (now, now, rating.id))
            self.env.invalidate_all()
            self.keep(s.get('key', 'chat') + '_rating', rating)
            if s.get('rating_message'):  # the line the operator sees about it
                label = odoo.tools.translate.code_translations.get_python_translations('im_livechat', self.conf['code']).get('Rating', 'Rating')
                chat.message_post(
                    body=markupsafe.Markup('<div class="o_mail_notification o_hide_author">%s: '
                                           '<img class="o_livechat_emoji_rating" src="%s" alt="rating"/></div>')
                    % (label, rating.rating_image_url),
                    message_type='notification', rating_id=rating.id, subtype_xmlid='mail.mt_comment')
        self.keep(s.get('key', 'chat'), chat)

    def step_people(self, s):
        """`count` made-up mailing contacts on mailing lists, from the first and last names of the story file."""
        first, last = (self.story['names'][part][self.lang] for part in ('first', 'last'))
        mobile = {'en': '+1 512-555-0{:03d}', 'hu': '+36 20 555 0{:03d}', 'es': '+34 600 000 {:03d}', 'ro': '+40 740 000 {:03d}'}[self.lang]
        rows = []
        for i in range(s.get('from', 0), s.get('from', 0) + s['count']):
            a, b = first[i % len(first)], last[(i * 5 + i // len(first)) % len(last)]
            plain = unicodedata.normalize('NFKD', f'{a}.{b}{i if i >= len(first) * 5 else ""}').encode('ascii', 'ignore').decode().lower().replace(' ', '')
            rows.append({'name': f'{b} {a}' if self.lang == 'hu' else f'{a} {b}', 'email': f'{plain}@mail.example',
                         'list_ids': [(6, 0, [self.ids[key] for key in s['lists']])], 'country_id': self.env.company.country_id.id,
                         **({'mobile': mobile.format(100 + i)} if s.get('mobile') and i < 100 else {})})
        self.at(s.get('at', -90))
        self.keep(s.get('key', 'people'), self.env['mailing.contact'].create(rows)[:1])

    def step_mailing(self, s):
        """A mailing. With `sent`, it is written down as sent, with that share (%) of recipients who opened, clicked, …; nothing goes out."""
        moment = self.at(s.get('at'))
        sms = s.get('kind') == 'sms'
        vals = {k: self.value(v) for k, v in s.get('values', {}).items()}
        vals.update(subject=self.value(s['subject']), mailing_type='sms' if sms else 'mail', user_id=self.user.id)
        if sms:
            vals['body_plaintext'] = self.value(s.get('body', ''))
        elif s.get('body'):
            vals['body_arch'] = vals['body_html'] = self.value(s['body'])
        model = s.get('model', 'mailing.list')
        vals['mailing_model_id'] = self.env['ir.model']._get_id(model)
        if model == 'mailing.list':
            vals['contact_list_ids'] = [(6, 0, [self.ids[key] for key in s['lists']])]
        else:
            vals['mailing_domain'] = self.value(s['domain'])
        mailing = self.env['mailing.mailing'].with_user(self.user).create(vals)
        self.keep(s['key'], mailing)
        if s.get('sent'):
            field = 'mobile' if sms else 'email'
            people = (self.env['mailing.contact'].search([('list_ids', 'in', mailing.contact_list_ids.ids), (field, '!=', False)], order='id')
                      if model == 'mailing.list' else self.env[model].with_context(active_test=False).search(ast.literal_eval(vals['mailing_domain'])))
            total, traces = len(people), []
            limit = {k: round(total * s.get(k, 0) / 100) for k in ('opened', 'clicked', 'replied', 'bounced')}
            for i, one in enumerate(people):
                order = (i * 37) % total if total % 37 else i  # spread the results over the list
                number = one[field] if sms else (one.email if model == 'mailing.list' else one.email_from)
                seen = moment + datetime.timedelta(minutes=5 + order * 3)
                trace = {'trace_type': 'sms' if sms else 'mail', 'model': one._name, 'res_id': one.id, 'mass_mailing_id': mailing.id,
                         'sms_number' if sms else 'email': number, 'sent_datetime': moment, 'trace_status': 'sent'}
                if order >= total - limit['bounced']:
                    trace.update(trace_status='bounce', failure_type='sms_number_format' if sms else 'mail_bounce')
                elif order < limit['replied']:
                    trace.update(trace_status='reply', open_datetime=seen, reply_datetime=seen)
                elif order < limit['opened']:
                    trace.update(trace_status='open', open_datetime=seen)
                if order < limit['clicked']:
                    trace.update(links_click_datetime=seen)
                traces.append(trace)
            self.env['mailing.trace'].create(traces)
            mailing.write({'state': 'done', 'sent_date': moment})
        if s.get('schedule'):
            mailing.write({'schedule_type': 'scheduled', 'schedule_date': self.value(s['schedule']), 'state': 'in_queue'})

    def step_deliver(self, s):
        """Send out everything that is left on an order, or do one transfer."""
        self.at(s.get('at'))
        self.env.invalidate_all()
        if 'record' in s:
            # Lines nobody filled in become a backorder with `backorder`, otherwise the transfer is done as a whole.
            picking = self.env['stock.picking'].with_user(self.user).browse(self.ids[s['record']])
            if s.get('backorder'):
                picking.move_ids.filtered('quantity').picked = True
            picking.with_context(skip_backorder=True).button_validate()
            return
        order = self.env['sale.order'].with_user(self.user).browse(self.ids[s['order']])
        order.picking_ids.filtered(lambda p: p.state not in ('done', 'cancel')).with_context(skip_backorder=True).button_validate()
        self.keep(s['order'] + '_out', order.picking_ids.sorted('id')[-1])

    def till_log(self, number):
        """The log of one day: card and cash sales; on the last day the closing says 800 more than the receipts."""
        from odoo.addons.l10n_hu_opf.tests.common import LogBuilder
        day = (self.today - datetime.timedelta(days=43 - number)).strftime('%Y-%m-%d')
        log = LogBuilder('A12345678', (self.env.company.vat_hu or '')[:8], number, f'{day}T08:00:00+01:00').day_open(number, f'{day}T08:01:00+01:00')
        sales = [('Asztali lámpa', 18900), ('Tárgyalószék', 45900), ('Kábeldoboz', 6900), ('Könyvespolc', 80600)]
        for i, (name, amount) in enumerate(sales, 1):
            paid = {'cash' if i % 2 else 'card': amount}
            log.receipt(f'{number:04d}/{i:05d}', f'{day}T{9 + i:02d}:15:00+01:00', [(name, amount, 'C00')], **paid)
        total = sum(amount for _name, amount in sales)
        log.daily_report(number, f'{day}T18:05:00+01:00', {'C00': total + (800 if number == 42 else 0)})
        target = os.path.join(self.tmp, log.file_name)
        Path(target).write_bytes(log.p7b())
        return target

    def step_invoice(self, s):
        """Invoice an order: all of it, or a down payment of `percent`. `post` and `pay` go further."""
        moment = self.at(s.get('at'))
        self.env.invalidate_all()
        order = self.env['sale.order'].with_user(self.user).browse(self.ids[s['order']])
        before = order.invoice_ids
        method = {'advance_payment_method': 'percentage', 'amount': s['percent']} if 'percent' in s else {}
        self.env['sale.advance.payment.inv'].with_user(self.user).with_context(
            active_model='sale.order', active_ids=order.ids, active_id=order.id).create(method).create_invoices()
        invoice = order.invoice_ids - before
        invoice.invoice_date = moment.date()
        self.keep(s['key'], invoice)
        if s.get('post') or s.get('pay'):
            invoice.action_post()
        if s.get('pay'):
            self.step_pay({'key': s['key']})

    def step_folder(self, s):
        """A folder of the Documents app with its rights: `access` is a list of [user or group, role, last day]."""
        from odoo.addons.document_management.tools.service import service, unmarked
        rows = []
        for holder, role, *until in s.get('access', []):
            record = self.env.ref(holder[5:]) if holder.startswith('@xml:') else self.env[self.models[holder[1:]]].browse(self.ids[holder[1:]])
            rows.append(Command.create({'user_id' if record._name == 'res.users' else 'group_id': record.id, 'role': role,
                                        'expires_on': self.value(until[0]) if until else False}))
        self.keep(s['key'], unmarked(service(self.env['document.folder']).create({
            'name': self.value(s['name']), 'parent_id': self.ids[s['parent']] if 'parent' in s else False,
            'inherit_access': 'parent' in s, 'access_ids': rows})))

    def step_move(self, s):
        """Short form for an invoice, bill or refund. A line is [product or a text of several words, quantity, price]; the price is a round sum
        (see ROUND), or in the currency of the document with `raw`."""
        moment = self.at(s.get('at'))
        lines = []
        for product, quantity, *price in s['lines']:
            line = {'quantity': quantity}
            if isinstance(product, str) and ' ' not in product:
                line['product_id'] = self.ids[product]
            else:
                line['name'] = self.value(product)
            if price:
                line['price_unit'] = price[0] if s.get('raw') else self.value({'round': price[0]})
            lines.append(Command.create(line))
        move = self.env['account.move'].with_user(self.user).create({
            'move_type': s.get('type', 'out_invoice'), 'partner_id': self.ids[s['partner']], 'invoice_date': moment.date(),
            'date': moment.date(), **{k: self.value(v) for k, v in s.get('values', {}).items()}, 'invoice_line_ids': lines})
        self.keep(s['key'], move)
        if s.get('post') or s.get('pay'):
            if 'delivery_date' in s.get('values', {}):  # a later computation empties it
                move.delivery_date = self.value(s['values']['delivery_date'])
            move.action_post()
        if s.get('pay'):
            self.step_pay({'key': s['key'], 'at': s.get('at') if s['pay'] is True else s['pay']})

    def step_pay(self, s):
        self.at(s.get('at'))
        invoice = self.env['account.move'].with_user(self.user).browse(self.ids[s['key']])
        self.env['account.payment.register'].with_user(self.user).with_context(
            active_model='account.move', active_ids=invoice.ids).create({}).action_create_payments()

    def step_write(self, s):
        self.at(s.get('at'))
        self.env.invalidate_all()
        if s['key'].startswith('@xml:'):
            record = self.env.ref(s['key'][5:])
        else:
            record = self.env[self.models[s['key']]].with_user(self.user).browse(self.ids[s['key']])
        record = record.sudo(s.get('sudo', False))  # for records only the program itself may change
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

    def step_stock(self, s):
        """Goods found at a count: lines of [product, quantity, location or null, lot or null, package or null]."""
        moment = self.at(s.get('at'))
        for product, quantity, *rest in s['lines']:
            location, lot, package = (list(rest) + [None] * 3)[:3]
            values = {'product_id': self.ids[product], 'inventory_quantity': quantity,
                      'location_id': self.ids[location] if location else self.env.ref('stock.stock_location_stock').id}
            if lot:
                values['lot_id'] = self.ids[lot]
            if package:
                values['package_id'] = self.ids[package]
            quant = self.env['stock.quant'].with_user(self.user).with_context(inventory_mode=True).create(values)
            quant.with_context(inventory_name=self.value(s.get('name'))).action_apply_inventory()
        lines = self.env['stock.move.line'].search([('is_inventory', '=', True)], order='id desc', limit=len(s['lines']))
        lines.date = moment
        lines.move_id.date = moment

    def step_purchase(self, s):
        """Short form for a request for quotation. The price of a line is a round sum (see ROUND), or from the product."""
        moment = self.at(s.get('at'))
        lines = [Command.create({'product_id': self.ids[product], 'product_qty': quantity, 'date_planned': moment + datetime.timedelta(days=7),
                                 **({'price_unit': self.value({'round': price[0]})} if price else {})})
                 for product, quantity, *price in s['lines']]
        order = self.env['purchase.order'].with_user(self.user).create({
            'partner_id': self.ids[s['partner']], 'date_order': moment, **{k: self.value(v) for k, v in s.get('values', {}).items()},
            'order_line': lines})
        self.keep(s['key'], order)
        if s.get('then'):
            getattr(order, s['then'])()
            order.date_approve = moment
        if 'receive' in s:
            moment = self.at(s['receive'])
            for picking in order.picking_ids:
                picking.with_context(skip_backorder=True).button_validate()
                picking.date_done = moment

    def path(self, s):
        if 'path' in s:  # may name records: /odoo/m-res.currency/@xml:base.EUR
            return re.sub(r'@[\w:.]+', lambda m: str(self.value(m[0])), self.value(s['path']))
        if link := s.get('unsubscribe'):  # the link at the bottom of a mailing
            contact = self.env['mailing.contact'].browse(self.ids[link['contact']])
            url = self.env['mailing.mailing'].browse(self.ids[link['mailing']])._get_unsubscribe_url(contact.email, contact.id)
            return url[url.index('/mailing/'):]
        if s.get('website'):
            return self.env[self.models[s['record']]].browse(self.ids[s['record']]).website_url
        if s.get('pos'):  # the till itself
            return f"/pos/ui?config_id={self.ids[s['pos']]}&from_backend=1"
        if s.get('portal'):
            return self.env[self.models[s['record']]].browse(self.ids[s['record']]).get_portal_url()
        action = s['open'] if 'open' in s else ACTIONS.get(self.models[s['record']])
        path = f'/odoo/action-{action}' if action else f"/odoo/m-{self.models[s['record']]}"
        if s.get('record'):
            path += f"/{self.ids[s['record']]}"
        query = [f"view_type={s['view']}"] if s.get('view') else []
        query += ['debug=1'] if s.get('debug') else []
        return path + ('?' + '&'.join(query) if query else '')

    def step_attendance(self, s):
        """Working days of several employees. `extra` and `absent`: every how many days one of them stays longer or is away."""
        for number, key in enumerate(s['employees']):
            for day in range(s['from'], s['to'] + 1):
                if (self.today + datetime.timedelta(days=day)).weekday() > 4 or day % s.get('absent', {}).get(key, 10**6) == 0:
                    continue
                start, end = 52 + (day * 7 + number * 5) % 14, (day * 5 + number * 3) % 16
                long = day % s.get('extra', {}).get(key, 10**6) == 0
                self.env['hr.attendance'].create({
                    'employee_id': self.ids[key],
                    'check_in': self.value({'day': day, 'hour': f'{7 + start // 60}:{start % 60}'}),
                    'check_out': self.value({'day': day, 'hour': f'{18 if long else 17}:{end + (20 if long else 0)}'})})

    def step_hours(self, s):
        """Time spent on a task: lines of [day, hours, text, employee]."""
        task = self.env['project.task'].browse(self.ids[s['task']])
        for day, hours, text, who in s['lines']:
            moment = self.at(day)
            self.env['account.analytic.line'].create({
                'project_id': task.project_id.id, 'task_id': task.id, 'date': moment.date(), 'unit_amount': hours,
                'name': self.value(text), 'employee_id': self.ids[who],
                **{k: self.value(v) for k, v in s.get('values', {}).items()}})

    def step_reading(self, s):
        """Prices read from a competitor's page: `price` is a share of our own price, `stock: false` is sold out."""
        self.at(s.get('at'))
        listing = self.env['competitor.listing'].browse(self.ids[s['listing']])
        own = listing.product_tmpl_id.list_price
        price = round(own * s['price'], 2 if own < 1000 else 0)
        listing._record({'price': price, 'method': s.get('method', 'jsonld'), 'title': listing.product_tmpl_id.name,
                         'availability': 'in_stock' if s.get('stock', True) else 'out_of_stock'}, datetime.datetime.now())

    def step_respond(self, s):
        """Someone fills in a survey. `answers` follow the questions: the number of an option (a list for several),
        the row numbers with their choices for a matrix, a text or {number: x}; null skips the question."""
        self.at(s.get('at'))
        survey = self.env['survey.survey'].browse(self.ids[s['survey']])
        partner = self.env['res.partner'].browse(self.ids[s['partner']]) if s.get('partner') else self.env['res.partner']
        entry = survey.sudo()._create_answer(partner=partner, email=s.get('email'), check_attempts=False)
        self.env.cr.execute('UPDATE survey_user_input SET start_datetime = %s WHERE id = %s',
                            [entry.create_date - datetime.timedelta(minutes=s.get('minutes', 3)), entry.id])
        entry.invalidate_recordset()
        for question, answer in zip(survey.question_ids.sorted('sequence'), s['answers']):
            options = question.suggested_answer_ids.sorted('sequence')
            if isinstance(answer, dict) and set(answer) == {'number'}:
                answer = str(answer['number'])
            elif isinstance(answer, dict) and question.question_type == 'matrix':
                rows = question.matrix_row_ids.sorted('sequence')
                answer = {str(rows[row - 1].id): [str(options[choice - 1].id)] for row, choice in answer.items()}
            elif isinstance(answer, int):
                answer = str(options[answer - 1].id)
            elif isinstance(answer, list):
                answer = [str(options[number - 1].id) for number in answer]
            else:
                answer = self.value(answer)
            entry._save_lines(question, answer or ([] if question.question_type == 'multiple_choice' else ''))
        if not s.get('open'):
            entry._mark_done()
        else:
            entry.state = 'in_progress'
        self.keep(s.get('key', 'answer'), entry)

    def step_make(self, s):
        """Short form for a manufacturing order. `done` is the quantity that is produced at once."""
        moment = self.at(s.get('at'))
        product = self.env['product.product'].browse(self.ids[s['product']])
        order = self.env['mrp.production'].with_user(self.user).create({
            'product_id': product.id, 'product_qty': s.get('qty', 1), 'product_uom_id': product.uom_id.id,
            'date_start': moment, **{k: self.value(v) for k, v in s.get('values', {}).items()}})
        self.keep(s['key'], order)
        for name in s.get('then', ['action_confirm']):
            getattr(order, name)()
        if order.workorder_ids:
            self.keep(f"{s['key']}_wo", order.workorder_ids[0])
        if s.get('done'):
            order.qty_producing = s['done']
            order._set_qty_producing()
            order.with_context(skip_backorder=True, skip_consumption=True).button_mark_done()

    def step_till(self, s):
        """A day at a point of sale. Orders: {lines: [[product, quantity, discount]], partner, method, hour, key, invoice}.
        The register stays open unless `close` is set; `counted` is the difference of the cash count at the end."""
        config = self.env['pos.config'].browse(self.ids[s['config']])
        self.at(s.get('at'))
        if not config.current_session_id:
            config.with_user(self.user).open_ui()
            config.current_session_id.set_opening_control(self.value(s.get('opening', 0)), '')
        session = config.current_session_id
        self.keep(s.get('key', f"{s['config']}_session"), session)
        for number, order in enumerate(s.get('orders', [])):
            partner = self.env['res.partner'].browse(self.ids[order['partner']]) if order.get('partner') else self.env['res.partner']
            moment = self.value({'day': s.get('at', 0), 'hour': order.get('hour', f'{8 + number // 2}:{number * 17 % 60:02d}')})
            clock.move(moment)
            lines = []
            for key, quantity, *discount in order['lines']:
                product = self.env['product.product'].browse(self.ids[key])
                taxes = product.taxes_id.filtered(lambda t: t.company_id == config.company_id)
                price = config.pricelist_id._get_product_price(product, quantity) if config.pricelist_id else product.lst_price
                total = taxes.compute_all(price * (1 - (discount[0] if discount else 0) / 100), config.currency_id, quantity, product=product)
                lines.append(Command.create({
                    'product_id': product.id, 'full_product_name': product.display_name, 'qty': quantity, 'price_unit': price,
                    'discount': discount[0] if discount else 0, 'tax_ids': [Command.set(taxes.ids)], 'pack_lot_ids': [],
                    'price_subtotal': total['total_excluded'], 'price_subtotal_incl': total['total_included'],
                    'uuid': str(uuid.uuid5(uuid.NAMESPACE_OID, f"{session.id}-{number}-{key}"))}))
            total = config.currency_id.round(sum(line[2]['price_subtotal_incl'] for line in lines))
            base = config.currency_id.round(sum(line[2]['price_subtotal'] for line in lines))
            kind = order.get('method', 'cash' if number % 3 == 0 else 'bank')
            method = config.payment_method_ids.filtered(lambda m: m.type == kind)[:1]
            code = str(uuid.uuid5(uuid.NAMESPACE_OID, f'{session.id}-{number}'))
            self.env['pos.order'].with_user(self.user).sync_from_ui([{
                'name': f'Order {session.id:05d}-001-{number + 1:04d}',
                'uuid': code, 'access_token': code, 'sequence_number': number + 1, 'session_id': session.id, 'user_id': self.user.id,
                'date_order': fields.Datetime.to_string(moment), 'partner_id': partner.id, 'lines': lines,
                'pricelist_id': config.pricelist_id.id, 'fiscal_position_id': False, 'last_order_preparation_change': '{}',
                'amount_total': total, 'amount_tax': total - base, 'amount_paid': total, 'amount_return': 0, 'state': 'paid',
                'to_invoice': order.get('invoice', False),
                'payment_ids': [Command.create({'amount': total, 'name': fields.Datetime.to_string(moment), 'payment_method_id': method.id})]}])
            if order.get('key'):
                self.keep(order['key'], self.env['pos.order'].search([('uuid', '=', code)], limit=1))
        if s.get('close'):
            session.post_closing_cash_details(session.cash_register_balance_end + self.value(s.get('counted', 0)))
            answer = session.close_session_from_ui()
            if not answer.get('successful'):
                raise ValueError(answer)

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
        """setting: x, tab: x, mark: x, crop: <name>, filter: <domain>, and %field for the widget of a field."""
        s = dict(s)
        for name in ('do', 'mark', 'crop'):
            if isinstance(s.get(name), dict):  # other clicks or places per language
                s[name] = s[name][self.lang]
        if s.get('pos'):  # `cart` puts products on the order, `pay` goes on to the payment screen
            cart = [{'click': f"[data-product-id='{self.ids[key]}']"} for key, times in s.pop('cart', []) for _ in range(times)]
            pay = [{'click': '.pay-order-button'}, {'wait': '.payment-screen'}] if s.pop('pay', False) else []
            s = {'ready': '.pos .product-screen, .pos .screen-login, .pos .floor-map', **s, 'do': [*cart, *pay, *s.get('do', [])]}
        if domain := s.pop('filter', None):  # the custom filter window; the rules are typed into its code editor
            domain = re.sub(r'@[\w:.]+', lambda m: str(self.value(m[0])), domain)
            s = {'debug': True, 'crop': 'modal', 'hide': '.o_domain_selector_debug_container, .o_debug_manager', **s, 'do': [
                {'click': '.o_searchview_dropdown_toggler'}, {'click': '.o_add_custom_filter'},
                {'fill': ['.modal .o_domain_selector_debug_container textarea', domain]}, {'key': 'Tab'}, *s.get('do', [])]}
        if box := s.pop('setting', None):
            box = f'.o_setting_box:has({box})' if box[0] in '%.' else f'#{box}'
            box = f'{box} > .o_setting_left_pane, {box} > .o_setting_right_pane'
            s = {'open': 'base_setup.action_general_configuration', 'highlight': [box], 'crop': [box], 'pad': 14, **s}
        if tab := s.pop('tab', None):
            s['do'] = [{'click': f'a.nav-link[name="{tab}"]'}, *s.get('do', [])]
        if 'mark' in s:
            mark = s.pop('mark')
            s['highlight'] = mark if isinstance(mark, list) else [mark]
        if isinstance(s.get('crop'), str):
            if s['crop'] in CROPS:
                pad, *crop = CROPS[s['crop']]
                s = {'pad': pad, **s, 'crop': crop}
            else:
                s['crop'] = [s['crop']]

        def flat(steps):  # a list of steps can hold another one, by its YAML anchor
            return [one for step in steps for one in (flat(step) if isinstance(step, list) else [step])]

        def name_of(match):
            record = self.env.ref(match[1])
            return record.name if record._name == 'ir.ui.menu' else record.display_name

        def fields(value):
            if isinstance(value, str):
                value = re.sub(r'@name:([\w.]+)', name_of, value)  # entries of the Actions menu, menus
                value = re.sub(r'@xml:([\w.]+)', lambda m: str(self.env.ref(m[1]).id), value)  # buttons of actions
                value = re.sub(r'@(\w+)(\.\w+)?', lambda m: str(self.value(m[0])) if m[1] in self.ids else m[0], value)  # names and ids of records
                return re.sub(r'%([a-z]\w*)', r'.o_field_widget[name=\1]', value)
            if isinstance(value, list):
                return [fields(v) for v in value]
            return value
        if 'hide' in self.story:
            s = {'hide': self.story['hide'], **s}
        for name in ('highlight', 'crop', 'ready', 'hide'):
            if name in s:
                s[name] = fields(s[name])
        s['do'] = [{verb: [fields(arg[0]), *arg[1:]] if isinstance(arg, list) else fields(arg)}
                   for step in flat(s.get('do', [])) for verb, arg in step.items()]
        if app := s.pop('app', self.story.get('app')):
            s['app'] = self.env.ref(app).id
        return s

    def ui_steps(self, s):
        """Texts that are typed in may have language versions."""
        return [{verb: [arg[0], self.value(arg[1])] if isinstance(arg, list) else self.value(arg) if isinstance(arg, dict) else arg}
                for step in s.get('do', []) for verb, arg in step.items()]

    def step_shot(self, s):
        sid = s['id']
        if self.only and sid not in self.only:
            return
        self.at(0)
        s = self.short_forms(s)
        path = self.path(s)  # may write the access token of a portal page
        action = before = None
        if 'context' in s or 'domain' in s:  # other default filters, groupings and records, for this picture only
            action = self.env.ref(s.pop('window', s.get('open')))  # `window`: the one a server action opens
            before = {name: action[name] for name in ('context', 'domain')}
            if 'context' in s:
                action.context = repr({k: self.value(v) if isinstance(v, str) else v for k, v in s.pop('context').items()})
            if 'domain' in s:
                action.domain = repr([tuple(self.value(v) for v in term) if isinstance(term, list) else term for term in s.pop('domain')])
        s['answers'] = {call: self.texts(answer) for call, answer in s.get('answers', {}).items()}
        self.env.cr.commit()
        self.start_browser()
        self.browser('clock', {'now': self.today.isoformat() + 'Z'})
        raw = os.path.join(self.tmp, sid + '.png')
        if 'meanwhile' in s:  # what a background job does while the page is open
            job = s.pop('meanwhile')
            job['args'] = [arg if isinstance(arg, dict) and 'record' in arg else self.value(arg) for arg in job.get('args', [])]
            threading.Timer(job.get('after', 15), self.meanwhile, [job]).start()
        try:
            answer = self.browser('shot', {'full': sid in self.first, **s, 'path': path, 'do': self.ui_steps(s), 'out': raw})
        except RuntimeError as e:
            if action:
                action.write(before)
            if os.path.exists(raw + '.failed.png'):  # what the page looked like, to find the reason
                (Path(os.environ['DEMO_DATA']) / 'failed').mkdir(exist_ok=True)
                shutil.move(raw + '.failed.png', Path(os.environ['DEMO_DATA']) / 'failed' / f'{sid}.{self.lang}.png')
            self.result[sid] = f'FAILED {e}'
            return
        self.env.cr.commit()
        self.env.invalidate_all()  # the page may have saved something
        if action:
            action.write(before)
        if answer.get('areas'):
            note_areas(answer['areas'], answer['marks'], raw, sid, self.lang)
        self.result[sid] = store(raw, {'marks': answer['marks'], 'numbered': s.get('numbered', False)}, sid, self.lang, self.check)

    def texts(self, val):
        """The language versions anywhere in a structure, for answers that hold no record."""
        if isinstance(val, dict):
            return self.texts(val[self.lang]) if set(val) == set(LANGS) else {k: self.texts(v) for k, v in val.items()}
        return [self.texts(v) for v in val] if isinstance(val, list) else val

    def meanwhile(self, s):
        with self.env.registry.cursor() as cr:
            env = api.Environment(cr, SUPERUSER_ID, {'lang': self.conf['code'], 'tz': self.conf['tz']})
            named = lambda key: env[self.models[key]].browse(self.ids[key])
            getattr(named(s['key']), s['method'])(*[named(arg['record']) if isinstance(arg, dict) and 'record' in arg else arg
                                                    for arg in s['args']])

    def step_access_point(self, s):
        """The registration of the company at an e-invoicing network, in its demo or test mode; nothing is registered anywhere."""
        company = self.env.company
        key = self.env['certificate.key'].sudo()._generate_rsa_private_key(company)
        self.keep(s.get('key', 'access_point'), self.env['account_edi_proxy_client.user'].sudo().create({
            'id_client': f"example-{s['type']}-{company.id}", 'company_id': company.id, 'proxy_type': s['type'],
            'edi_mode': s.get('mode', 'demo'), 'edi_identification': s['identification'], 'private_key_id': key.id,
            'refresh_token': 'example'}))

    def step_label(self, s):
        """Picture of a label from a label printer (ZPL). `replace` holds changes of its code, as [old, new]."""
        if self.only and s['id'] not in self.only:
            return
        record, data = self.ids[s['record']], None
        if self.models[s['record']] == 'product.product':  # as the wizard of the product labels asks for it
            data = {'active_model': 'product.product', 'quantity_by_product': {str(record): 1}}
        code, _type = self.env['ir.actions.report'].with_user(self.user)._render_qweb_text(s['report'], [record], data=data)
        code = html.unescape(code.decode())
        for old, new in s.get('replace', []):
            if old not in code:
                raise ValueError(f'{old} is not in the label')
            code = code.replace(old, new)
        label, gap = zpl.draw(code, s.get('height', 330)), 24
        sheet = Image.new('RGB', (label.width + 2 * gap, label.height + 2 * gap), '#d5dae1')
        sheet.paste(label, (gap, gap))
        raw = Path(self.tmp) / f"{s['id']}.png"
        sheet.save(raw)
        self.result[s['id']] = store(raw, {'marks': [], 'numbered': False}, s['id'], self.lang, self.check)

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

    def step_letter(self, s):
        """Picture of an e-mail as the customer receives it. Nothing is sent, only its text is made."""
        if self.only and s['id'] not in self.only:
            return
        self.at(s.get('at', 0))
        if 'group_message' in s:  # a message of a mailing list, with the links that every member gets below it
            message = self.env['mail.group.message'].browse(self.ids[s['group_message']])
            site = 'https://www.eyssen.example/groups'
            footer = self.env['ir.qweb'].with_context(lang=self.conf['code'])._render('mail_group.mail_group_footer', {
                'mailto': 'community@eyssen.example', 'group_url': f"{site}/{self.env['ir.http']._slug(message.mail_group_id)}",
                'unsub_label': f'{site}?unsubscribe', 'unsub_url': f'{site}?unsubscribe'}, minimal_qcontext=True)
            return self.show_letter(s, f'<h3>{message.subject}</h3>{message.body}{footer}')
        if 'text' in s:
            return self.show_letter(s, self.value(s['text']))
        if 'values' in s:  # an automatic answer of the mail server, made from a template with these values
            values = {k: self.value(v) for k, v in s['values'].items()}
            body = self.env['ir.qweb'].with_context(lang=self.conf['code'])._render(
                s['template'], {'res_company': self.env.company, **values}, minimal_qcontext=True)
            return self.show_letter(s, body)
        template = self.env.ref(s['template']).with_user(self.user).with_context(**s.get('context', {}))
        if template._name == 'ir.ui.view':
            body = self.env['mail.render.mixin'].with_context(lang=self.conf['code'])._render_template(
                template.sudo(), model=self.models[s['record']], res_ids=[self.ids[s['record']]], engine='qweb_view',
                options={'post_process': True})[self.ids[s['record']]]
        else:
            body = template._render_field('body_html', [self.ids[s['record']]], compute_lang=True)[self.ids[s['record']]]
        if 'layout' in s:
            record = self.env[self.models[s['record']]].with_user(self.user).browse(self.ids[s['record']])
            body = record._notify_by_email_render_layout(
                self.env['mail.message'].new({'body': body, 'model': record._name, 'res_id': record.id}), [{
                    'has_button_access': True, 'button_access': {'url': record.get_base_url(), 'title': self.value(s['layout'])},
                    'actions': [], 'recipients': []}][0], False,
                {**record._notify_by_email_prepare_rendering_context(self.env['mail.message'].new({
                    'body': body, 'model': record._name, 'res_id': record.id}), {'lang': self.conf['code']}),
                 'email_notification_force_header': True})
        self.show_letter(s, body)

    def show_letter(self, s, body):
        """Picture of the text of an e-mail, opened from a file."""
        self.start_browser()
        target = Path(self.tmp) / 'letter.html'
        body = str(body).replace('https://erp.eyssen.example', f'http://127.0.0.1:{self.port}')
        if 'head' in s:  # sender, recipient and subject, as a mail program shows them
            body = ''.join(f'<div class="{html.escape(str(self.value(name)))}" style="padding:3px 0"><span style="display:inline-block;width:90px;color:#6b7280">'
                           f'{html.escape(str(self.value(title)))}</span><b>{html.escape(str(self.value(text)))}</b></div>'
                           for name, title, text in s['head']) + f'<hr style="border:0;border-top:1px solid #c9ced6;margin:12px 0">{body}'
        target.write_text(f'<meta charset="utf-8"><body style="margin:24px;font:14px Arial"><main style="max-width:680px">{body}</main>', 'utf8')
        self.step_shot({'pad': 14, 'crop': ['main'], **{k: v for k, v in s.items() if k in ('id', 'mark')},
                        'path': f'file://{target}', 'ready': 'main', 'full': False})

    def step_paper(self, s):
        """Picture of pages of a printed report, side by side. Marks: form fields by name, or a whole page."""
        sid = s['id']
        if self.only and sid not in self.only:
            return
        self.at(0)
        self.env['ir.config_parameter'].set_param('report.url', f'http://127.0.0.1:{self.port}')
        self.start_browser()  # the layout of the report is read from the server
        self.env.cr.commit()
        report, data = s.get('report'), None
        records = [i for key in s.get('records', [s['record']] if 'record' in s else [])
                   for i in (self.ids[key] if isinstance(self.ids[key], list) else [self.ids[key]])]
        if s.get('wizard'):  # a sheet of product labels, as the wizard of the labels prints it
            report, data = self.env[self.models[s['wizard']]].browse(self.ids[s['wizard']])._prepare_report_data()
            data = json.loads(json.dumps(data))  # as the browser sends it: the ids of products become texts
        if 'attachment' in s:  # the newest PDF file in the chatter of a record
            content = self.env['ir.attachment'].search([
                ('res_model', '=', self.models[s['attachment']]), ('res_id', '=', self.ids[s['attachment']]),
                ('mimetype', '=', 'application/pdf')], order='id desc', limit=1).raw
        else:
            content, _type = self.env['ir.actions.report'].with_user(self.user)._render_qweb_pdf(report, records, data=data)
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
            if 'highlight_box' in s and number == s['pages'][0]:  # left, top, right, bottom, in percent of the page
                x, y, r, b = (v / 100 for v in s['highlight_box'])
                marks.append({'x': left + x * image.width, 'y': gap + y * image.height,
                              'r': left + r * image.width, 'b': gap + b * image.height})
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
            subprocess.run(['dropdb', '--if-exists', '--force', self.db], check=True, stderr=subprocess.DEVNULL)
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
                keep_modules(registry)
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
                            where = traceback.extract_tb(e.__traceback__)[-1]
                            cr.rollback()
                            self.env.invalidate_all()
                            name = isinstance(arg, dict) and (arg.get('id') or arg.get('key')) or kind
                            self.result[f'{kind} {name}'] = f'FAILED {type(e).__name__}: {str(e)[:300]} ({where.filename.split("/addons/")[-1]}:{where.lineno})'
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
                subprocess.run(['dropdb', '--if-exists', '--force', self.db], check=False)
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
                  port=args.port or free_port())
    story.run(keep=args.keep or args.reuse, reuse=args.reuse)
    for sid, state in story.result.items():
        print(f'{args.lang} {state:8} {sid}')
    sys.exit(any(state.startswith('FAILED') for state in story.result.values()))
