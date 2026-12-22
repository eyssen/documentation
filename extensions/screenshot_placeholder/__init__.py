"""``.. screenshot::`` directive — a screenshot, or a placeholder while it is still to be made.

The picture is looked up by its id, first in the language of the build and then in English::

    content/screenshots/<first word of the id>/<id>.<lang>.webp
    content/screenshots/<first word of the id>/<id>.webp

As soon as one of them exists it replaces the placeholder. The pictures are made by ``demo/``.

The spec (what the screenshot must show) lives in the source so nobody has to
rethink it when taking the picture. Options are NOT extracted for translation
(internal spec, English only). Rendered as a faint, low-contrast box.

Usage::

    .. screenshot:: invoicing-settings-default-taxes
       :menu: Invoicing ‣ Configuration ‣ Settings
       :shows: Settings page, Taxes section, "Default Taxes" field set to 27%.
       :highlight: The "Default Taxes" field.
       :data: Company: YourCompany (HU); sales tax "27%"; purchase tax "27%".
       :module: account
       :notes: Light theme, 1440px wide, English UI.

The optional ``:alt:`` option is the alternative text of the picture.

Set ``screenshot_placeholders_hidden = True`` in conf.py to hide them all.
"""
import os

from docutils import nodes
from docutils.parsers.rst import directives
from sphinx.util.docutils import SphinxDirective

FIELDS = ('menu', 'shows', 'highlight', 'data', 'module', 'notes')


class screenshot_placeholder(nodes.General, nodes.Element):
    pass


def find_picture(app, sid):
    """Path of the picture relative to the source folder, or None."""
    lang = app.config.language
    names = [f'{sid}.webp']
    if lang and lang != 'en':
        names.insert(0, f'{sid}.{lang}.webp')
    for name in names:
        path = f"screenshots/{sid.split('-')[0]}/{name}"
        if os.path.exists(os.path.join(app.srcdir, path)):
            return path
    return None


class ScreenshotDirective(SphinxDirective):
    required_arguments = 1  # unique id (kebab-case), also the future image file name
    has_content = False
    option_spec = {f: directives.unchanged for f in (*FIELDS, 'alt')}

    def run(self):
        sid = self.arguments[0]
        picture = find_picture(self.env.app, sid)
        used_pictures(self.env).setdefault(self.env.docname, {})[sid] = picture
        if picture:
            return [nodes.image(uri='/' + picture, alt=self.options.get('alt', ''), classes=['o-screenshot'])]
        node = screenshot_placeholder()
        node['sid'] = sid
        for f in FIELDS:
            node[f] = self.options.get(f, '')
        if not node['shows']:
            return [self.state.document.reporter.warning(
                'screenshot placeholder %r has no :shows: option' % node['sid'], line=self.lineno)]
        return [node]


def used_pictures(env):
    """{docname: {id: picture path or None}} as it was when the pages were read."""
    if not hasattr(env, 'screenshot_pictures'):
        env.screenshot_pictures = {}
    return env.screenshot_pictures


def get_outdated(app, env, added, changed, removed):
    """Read a page again when a picture was added or removed, so no clean build is needed."""
    return [doc for doc, pictures in used_pictures(env).items()
            if doc not in removed and any(find_picture(app, sid) != old for sid, old in pictures.items())]


def purge_doc(app, env, docname):
    used_pictures(env).pop(docname, None)


def merge_info(app, env, docnames, other):
    used_pictures(env).update({d: p for d, p in used_pictures(other).items() if d in docnames})


def visit_html(self, node):
    if self.builder.config.screenshot_placeholders_hidden:
        raise nodes.SkipNode
    esc = self.encode
    rows = ''.join(
        '<dt>%s</dt><dd>%s</dd>' % (f, esc(node[f])) for f in FIELDS if node[f])
    self.body.append(
        '<div class="o-screenshot-placeholder" data-screenshot-id="%s">'
        '<span class="o-screenshot-placeholder-title">screenshot: %s</span><dl>%s</dl></div>'
        % (esc(node['sid']), esc(node['sid']), rows))
    raise nodes.SkipNode


def skip(self, node):
    raise nodes.SkipNode


def setup(app):
    app.add_config_value('screenshot_placeholders_hidden', False, 'html')
    app.add_node(screenshot_placeholder, html=(visit_html, None),
                 latex=(skip, None), text=(skip, None), gettext=(skip, None))
    app.add_directive('screenshot', ScreenshotDirective)
    app.connect('env-get-outdated', get_outdated)
    app.connect('env-purge-doc', purge_doc)
    app.connect('env-merge-info', merge_info)
    app.add_css_file('css/screenshot_placeholder.css')
    return {'env_version': 1, 'parallel_read_safe': True, 'parallel_write_safe': True}
