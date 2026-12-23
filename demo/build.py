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
import traceback
import uuid
import zoneinfo
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = HERE.parent
OWL = os.environ['OWL_SOURCE']
sys.path[:0] = [OWL, str(HERE / 'lib')]

# Several stories run at the same time: queries of one process only, or the shared memory of the computer runs out.
os.environ.setdefault('PGOPTIONS', '-c max_parallel_workers_per_gather=0 -c max_parallel_maintenance_workers=0')

import markupsafe  # noqa: E402
import openpyxl  # noqa: E402
import yaml  # noqa: E402
import odoo  # noqa: E402
from odoo import SUPERUSER_ID, Command, api, fields  # noqa: E402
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


def free_port():
    """Several stories may run at the same time."""
    with socket.socket() as probe:
        probe.bind(('127.0.0.1', 0))
        return probe.getsockname()[1]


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
            key, _, name = val[1:].partition('.')
            return self.env[self.models[key]].browse(self.ids[key])[name] if name else self.ids[key]
        if isinstance(val, dict) and set(val) == set(LANGS):
            return self.value(val[self.lang])
        if isinstance(val, dict) and set(val) == {'day'}:
            return self.today + datetime.timedelta(days=val['day'])
        if isinstance(val, dict) and set(val) == {'day', 'hour'}:  # a local time: {day: -1, hour: "8:02"}
            hour, minute = map(int, str(val['hour']).split(':'))
            day = datetime.date.fromisoformat(val['day']) if isinstance(val['day'], str) else self.today + datetime.timedelta(days=val['day'])
            local = datetime.datetime.combine(day, datetime.time(hour, minute))
            return local.replace(tzinfo=zoneinfo.ZoneInfo(self.conf['tz'])).astimezone(datetime.timezone.utc).replace(tzinfo=None)
        if isinstance(val, dict) and set(val) == {'amount'}:
            return val['amount'][self.conf['currency']]
        if isinstance(val, dict) and set(val) == {'round'}:  # a round sum, the same example in every currency
            return val['round'] * ROUND[self.conf['currency']]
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
                return {k: plain(x) for k, x in v.items()} if isinstance(v, dict) and set(v) != set(LANGS) else self.value(v)
            return plain(val['raw'])
        if isinstance(val, dict) and set(val) == {'replace'}:  # lines instead of the ones that are there
            return [Command.clear(), *self.value(val['replace'])]
        if isinstance(val, dict) and set(val) == {'split'}:  # shares on several analytic accounts
            return {str(self.ids[key]): share for key, share in val['split']}
        if isinstance(val, dict) and set(val) == {'image'}:
            return drawings.product_image(val['image'])
        if isinstance(val, dict) and set(val) == {'logo'}:
            return drawings.wordmark(self.value(val['logo']))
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
        # The cash journal has a currency of its own, so without one the bank would not be proposed for payments.
        env['account.journal'].search([('type', '=', 'bank')]).write({'currency_id': currency.id})
        if tax := dict(world['sales_tax'].get(lang, {})):
            group = tax.pop('group')
            company.account_sale_tax_id.write({**tax, 'invoice_label': tax['name']})
            company.account_sale_tax_id.tax_group_id.name = group
        env['product.pricelist'].with_context(active_test=False).search([]).write({'currency_id': currency.id})
        user = env.ref('base.user_admin')
        user.write({'name': world['user'][lang], 'lang': conf['code'], 'tz': conf['tz'], 'password': PASSWORD,
                    'email': 'sales@eyssen.example', 'signature': False, 'eyssen_color_scheme': 'light'})
        category = env['product.category'].search([], limit=1).with_company(company)
        for key, record in {  # what the chart of accounts brings along
                'company': company, 'sale_tax': company.account_sale_tax_id, 'purchase_tax': company.account_purchase_tax_id,
                'income': category.property_account_income_categ_id, 'expense': category.property_account_expense_categ_id,
                **{kind: env['account.journal'].search([('type', '=', kind), ('company_id', '=', company.id)], limit=1)
                   for kind in ('bank', 'cash', 'sale', 'purchase', 'general')}}.items():
            self.keep(key, record)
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
                             'info@yourcompany.com': world['company_email'], '+1 555-555-5556': conf['phone'],
                             'tel:+1 (650) 555-0111': 'tel:' + conf['phone'], '+1 (650) 555-0111': conf['phone']}.items():
                env.cr.execute("UPDATE ir_ui_view SET arch_db = replace(arch_db::text, %s, %s)::jsonb WHERE arch_db::text LIKE %s",
                               (old, new, f'%{old}%'))
        company.partner_id.lang = conf['code']
        env.ref('base.public_user').with_context(active_test=False).lang = conf['code']  # pages without a login, such as the kiosk
        self.user = user

        def partner(key, spec, parent=None):
            record = env['res.partner'].create({
                'name': spec['name'][lang], 'is_company': spec.get('company', False), 'lang': conf['code'],
                'parent_id': parent.id if parent else False, 'type': spec.get('type', 'contact'),
                'country_id': country.id, 'state_id': env.ref(conf['state']).id if 'state' in conf else False,
                'email': spec.get('email', False),
                'is_customer': not spec.get('supplier', False), 'is_supplier': spec.get('supplier', False),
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
        def plain(value):
            return [plain(v) for v in value] if isinstance(value, list) else self.value(value)
        context = {k: plain(v) for k, v in s.get('context', {}).items()}
        record = self.env[s['model']].with_user(self.user).with_context(**context).create({k: self.value(v) for k, v in s['values'].items()})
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

    def step_find(self, s):
        """Name a record that Odoo made itself: the newest one behind a field, or the first one of a search."""
        self.env.invalidate_all()
        if 'field' in s:
            key, name = s['field']
            records = self.env[self.models[key]].browse(self.ids[key]).mapped(name)
            self.keep(s['key'], records.sorted('id')[-1])
        else:
            domain = [tuple(self.value(v) for v in term) if isinstance(term, list) else term for term in s['domain']]
            self.keep(s['key'], self.env[s['model']].search(domain, order=s.get('order'), limit=1))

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
        """What a scheduled job would have done by now."""
        self.env.cr.commit()
        getattr(self.env[s['model']].sudo(), s['method'])()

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
                message_type=s.get('kind', 'comment'), subtype_xmlid='mail.mt_comment', notify_author=False)

    def step_deliver(self, s):
        """Send out everything that is left on an order, or do one transfer."""
        self.at(s.get('at'))
        self.env.invalidate_all()
        if 'record' in s:
            self.env['stock.picking'].with_user(self.user).browse(self.ids[s['record']]).with_context(skip_backorder=True).button_validate()
            return
        order = self.env['sale.order'].with_user(self.user).browse(self.ids[s['order']])
        order.picking_ids.filtered(lambda p: p.state not in ('done', 'cancel')).with_context(skip_backorder=True).button_validate()
        self.keep(s['order'] + '_out', order.picking_ids.sorted('id')[-1])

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

    def step_move(self, s):
        """Short form for an invoice, bill or refund. A line is [product, quantity, price]; the price is a round sum
        (see ROUND), or in the currency of the document with `raw`."""
        moment = self.at(s.get('at'))
        lines = []
        for product, quantity, *price in s['lines']:
            line = {'quantity': quantity}
            if isinstance(product, str):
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
        """Goods found at a count: lines of [product, quantity, location or null, lot or null]."""
        moment = self.at(s.get('at'))
        for product, quantity, *rest in s['lines']:
            location, lot = (list(rest) + [None, None])[:2]
            values = {'product_id': self.ids[product], 'inventory_quantity': quantity,
                      'location_id': self.ids[location] if location else self.env.ref('stock.stock_location_stock').id}
            if lot:
                values['lot_id'] = self.ids[lot]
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
        if s.get('website'):
            return self.env[self.models[s['record']]].browse(self.ids[s['record']]).website_url
        if s.get('pos'):  # the till itself
            return f"/pos/ui?config_id={self.ids[s['pos']]}"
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

        def flat(steps):  # a list of steps can hold another one, by its YAML anchor
            return [one for step in steps for one in (flat(step) if isinstance(step, list) else [step])]

        def fields(value):
            if isinstance(value, str):
                value = re.sub(r'@name:([\w.]+)', lambda m: self.env.ref(m[1]).display_name, value)  # entries of the Actions menu
                value = re.sub(r'@xml:([\w.]+)', lambda m: str(self.env.ref(m[1]).id), value)  # buttons of actions
                return re.sub(r'%([a-z]\w*)', r'.o_field_widget[name=\1]', value)
            if isinstance(value, list):
                return [fields(v) for v in value]
            return value
        for name in ('highlight', 'crop', 'ready'):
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
            action = self.env.ref(s['open'])
            before = {name: action[name] for name in ('context', 'domain')}
            if 'context' in s:
                action.context = repr({k: self.value(v) if isinstance(v, str) else v for k, v in s.pop('context').items()})
            if 'domain' in s:
                action.domain = repr([tuple(self.value(v) for v in term) for term in s.pop('domain')])
        self.env.cr.commit()
        self.start_browser()
        self.browser('clock', {'now': self.today.isoformat() + 'Z'})
        raw = os.path.join(self.tmp, sid + '.png')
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

    def step_letter(self, s):
        """Picture of an e-mail as the customer receives it. Nothing is sent, only its text is made."""
        if self.only and s['id'] not in self.only:
            return
        self.at(s.get('at', 0))
        template = self.env.ref(s['template']).with_user(self.user).with_context(**s.get('context', {}))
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
        self.start_browser()
        target = Path(self.tmp) / 'letter.html'
        body = str(body).replace('https://erp.eyssen.example', f'http://127.0.0.1:{self.port}')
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
                  port=args.port or free_port())
    story.run(keep=args.keep or args.reuse, reuse=args.reuse)
    for sid, state in story.result.items():
        print(f'{args.lang} {state:8} {sid}')
    sys.exit(any(state.startswith('FAILED') for state in story.result.values()))
