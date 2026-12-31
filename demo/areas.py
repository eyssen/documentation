#!/usr/bin/env python3
"""Put the places of the fields on new pictures into the theme (extensions/odoo_theme/image_regions).

    demo/areas.py [--force] [id ...]

The builder notes them in $DEMO_DATA/areas while it takes a picture. An entry of the theme stays as it is when the
picture did not change since the last commit. Texts written by hand (with an explanation) are never overwritten.
"""
import json
import os
import re
import subprocess
import sys
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent
notes = Path(os.environ.get('DEMO_DATA', os.path.expanduser('~/.cache/eyssen-docs-demo'))) / 'areas'
force, only = '--force' in sys.argv, {a for a in sys.argv[1:] if a[0] != '-'}
status = subprocess.run(['git', 'status', '--porcelain', '-uall', '--', 'content/screenshots'], cwd=DOCS, capture_output=True, text=True).stdout
touched = {line[3:].strip('"').rsplit('/', 1)[-1] for line in status.splitlines() if line[0] != 'D' and line[1] != 'D'}
present = {p.name for p in (DOCS / 'content').rglob('*') if p.is_file()}  # hand-made pictures have entries too


def framed(name):
    """A test for one place of a picture: is there a red frame around it?"""
    from PIL import Image  # needs WebP support
    image = Image.open(next((DOCS / 'content').rglob(name))).convert('RGB')
    width, height = image.size
    pixel = image.load()

    def red(x, y):
        r, g, b = pixel[min(max(x, 0), width - 1), min(max(y, 0), height - 1)]
        return r > 200 and g < 130 and b < 80

    def check(region):
        x, y, w, h = (region[1] * width / 100, region[2] * height / 100, region[3] * width / 100, region[4] * height / 100)
        near = range(-14, 15, 2)
        sides = (
            [any(red(int(x + w * k / 12), int(edge + d)) for d in near) for edge in (y, y + h) for k in range(1, 12)],
            [any(red(int(edge + d), int(y + h * k / 12)) for d in near) for edge in (x, x + w) for k in range(1, 12)],
        )
        return all(sum(side) >= .85 * len(side) for side in sides)

    return check


def dump(value):
    return json.dumps(value, ensure_ascii=False, separators=(',', ':'))


for lang in ('en', 'hu', 'es', 'ro'):
    path = DOCS / 'extensions/odoo_theme/image_regions' / f'{lang}.json'
    data = json.loads(path.read_text('utf8'))
    images, new, hand, unnamed = data['images'], 0, [], []
    for note in sorted(notes.glob(f'*.{lang}.json')):
        sid = note.name[:-len(f'.{lang}.json')]
        name = f'{sid}.webp' if lang == 'en' else f'{sid}.{lang}.webp'
        if (only and sid not in only) or name not in present or not (force or name in touched):
            continue
        width, height, found, missing = json.loads(note.read_text('utf8'))
        old = images.get(name)
        if old and (len(old) > 3 or any(len(r) > 5 for r in old[2])):
            hand.append(name)
            continue
        if missing and old:  # the name of a marked place is not on the screen: keep the known one if the frame is still there
            close = lambda a, b: all(abs(m - n) < 1.5 for m, n in zip(a[1:5], b[1:5]))
            is_framed = framed(name)
            kept = [r for r in old[2] if is_framed(r) and not any(close(r, f) or r[0] == f[0] for f in found)]
            found = (kept + found)[:3]
            missing = not kept
        if old:  # a document number is a poorer name than the known one
            for f in found:
                known = next((r[0] for r in old[2] if all(abs(m - n) < 1.5 for m, n in zip(r[1:5], f[1:5]))), None)
                if known and re.search(r'\d.*/|/.*\d|\d{4}', f[0]) and not re.search(r'\d', known):
                    f[0] = known
        if missing:
            unnamed.append(name)
        if found:
            images[name] = [width, height, found]
            new += 1
    gone = [name for name in images if name.endswith('.webp') and name not in present]  # Sphinx renames other pictures
    for name in gone:
        del images[name]
    lines = ',\n'.join(f'{dump(name)}:{dump(value)}' for name, value in images.items())  # one picture per line, for the diff
    path.write_text(f'{{"ui":{dump(data["ui"])},"images":{{{lines}}}}}\n', 'utf8')
    print(lang, 'written', new, '| gone', len(gone), '| by hand, look at them:', hand, '| a mark without a name:', len(unnamed), unnamed)
