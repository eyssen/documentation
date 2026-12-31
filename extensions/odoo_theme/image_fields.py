"""Look up only the pictured regions used by this guide and this locale."""
import json
import re
from functools import lru_cache
from pathlib import Path


@lru_cache(maxsize=4)
def catalog(language):
    path = Path(__file__).parent / 'image_regions' / f'{language}.json'
    return json.loads(path.read_text(encoding='utf-8')) if path.is_file() else {}


def add_areas(app, pagename, templatename, context, doctree):
    if not pagename.startswith(('applications/', 'administration/')):
        return
    lang = (app.config.language or 'en').split('_')[0].lower()
    if lang not in ('en', 'hu', 'es', 'ro'):
        return
    images = re.findall(r'<img\b[^>]*?\bsrc="[^"]*?_images/([^"/]+)"', context.get('body') or '')
    data = catalog(lang)
    areas = data.get('images', {})
    local = {key: areas[key] for key in images if key in areas}
    if local:
        context['image_areas'] = json.dumps({'ui': data['ui'], 'images': local}, ensure_ascii=False, separators=(',', ':'))

