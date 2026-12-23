#!/usr/bin/env python3
"""Draws the schematic pictures of the documentation from diagrams.yml, in every language. No database is needed.

    demo/diagrams.py [id ...] [--lang hu,es]
"""
import argparse
import html
import json
import subprocess
import sys
import tempfile
from pathlib import Path

import yaml
from PIL import Image

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE / 'lib'))
import chromium  # noqa: E402

OUT = HERE.parent / 'content/screenshots'
LANGS = ('en', 'hu', 'es', 'ro')
NAVY, BLUE, GREY, LINE, ORANGE, SOFT = '#0f1b3d', '#0b4a8f', '#5b6478', '#c3cad8', '#f26000', '#eef3fa'
WIDTH = 1000


class Drawing:
    def __init__(self, spec, lang):
        self.spec, self.lang, self.parts = spec, lang, []

    def text(self, value):
        """The text in this language; one plain text stands for all of them."""
        if isinstance(value, dict):
            value = value[self.lang]
        return html.escape(str(value)).replace('\n', '<br>')

    def box(self, x, y, w, h, text, fill='#fff', stroke=LINE, color=NAVY, size=17, weight=500, radius=12, line=2, align='center'):
        self.parts.append(f'<div class="b" style="left:{x}px;top:{y}px;width:{w}px;height:{h}px;background:{fill};border:{line}px solid {stroke};'
                          f'color:{color};font-size:{size}px;font-weight:{weight};border-radius:{radius}px;justify-content:{align}"><span>{text}</span></div>')

    def label(self, x, y, w, text, color=GREY, size=15, weight=400, back='none', anchor='-50%,-50%'):
        self.parts.append(f'<div class="l" style="left:{x}px;top:{y}px;width:{w}px;transform:translate({anchor});color:{color};font-size:{size}px;'
                          f'font-weight:{weight}"><span style="background:{back};padding:1px 6px">{text}</span></div>')

    def svg(self, inner):
        self.parts.insert(0, f'<svg width="{WIDTH}" height="{self.height}" style="position:absolute;left:0;top:0"><defs>'
                          + ''.join(f'<marker id="{n}" viewBox="0 0 10 10" refX="9" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">'
                                    f'<path d="M0 0L10 5L0 10z" fill="{c}"/></marker>' for n, c in (('a', BLUE), ('o', ORANGE)))
                          + f'</defs>{inner}</svg>')

    def flow(self):
        """Boxes on a grid with arrows between them. nodes: {key: [column, row, text, kind?]}, arrows: [[from, to, text?, kind?]]."""
        nodes, cols = self.spec['nodes'], self.spec.get('cols', 4)
        step, up = WIDTH / cols, self.spec.get('row', 130)
        w, h = self.spec.get('box', [int(step * 0.68), 74])
        self.height = int((max(n[1] for n in nodes.values()) + 1) * up)
        place = {k: ((n[0] + 0.5) * step, (n[1] + 0.5) * up) for k, n in nodes.items()}
        lines = ''
        for arrow in self.spec.get('arrows', []):
            a, b, text, kind = (*arrow, *[None] * (4 - len(arrow)))
            (x1, y1), (x2, y2) = place[a], place[b]
            if abs(y1 - y2) < up * 0.9:  # next to each other, also when a little higher or lower
                side = 1 if x2 > x1 else -1
                x1, x2 = x1 + side * (w / 2 + 4), x2 - side * (w / 2 + 6)
            else:
                side = 1 if y2 > y1 else -1
                y1, y2 = y1 + side * (h / 2 + 4), y2 - side * (h / 2 + 6)
            mark = kind == 'mark'
            lines += (f'<line x1="{x1}" y1="{y1}" x2="{x2}" y2="{y2}" stroke="{ORANGE if mark else BLUE}" stroke-width="{4 if mark else 2.5}" '
                      f'{"stroke-dasharray=\'7 6\'" if kind == "dash" else ""} marker-end="url(#{"o" if mark else "a"})"/>')
            if text:
                flat = abs(y1 - y2) < 1
                room = abs(x2 - x1) + 40 if flat else 190
                self.label((x1 + x2) / 2, (y1 + y2) / 2 - (h / 2 + 4 if flat else 0), room, self.text(text), size=14, back='#fff',
                           anchor='-50%,-50%')
        self.svg(lines)
        for key, node in nodes.items():
            x, y = place[key]
            kind = node[3] if len(node) > 3 else None
            style = {'mark': {'stroke': ORANGE, 'line': 4}, 'main': {'fill': NAVY, 'stroke': NAVY, 'color': '#fff'},
                     'soft': {'fill': SOFT}, 'plain': {'stroke': '#fff', 'color': GREY, 'weight': 400}}.get(kind, {})
            self.box(x - w / 2, y - h / 2, w, h, self.text(node[2]), size=self.spec.get('size', 17), **style)

    def timeline(self):
        """points: [[place 0-100, date, text, kind?]] on a line, spans: [[from, to, text, row, kind?]] above it."""
        spans, points = self.spec['spans'], self.spec['points']
        rows = max(s[3] for s in spans) + 1
        base, left, room = rows * 66 + 24, 90, WIDTH - 180
        self.height = base + self.spec.get('below', 100)
        at = lambda p: left + room * p / 100
        lines = f'<line x1="30" y1="{base}" x2="{WIDTH - 25}" y2="{base}" stroke="{NAVY}" stroke-width="3" marker-end="url(#a)"/>'
        for p, *_ in points:
            top = base - max([(s[3] + 1) * 66 - 16 for s in spans if p in s[:2]] or [0])
            lines += f'<line x1="{at(p)}" y1="{top}" x2="{at(p)}" y2="{base}" stroke="{LINE}" stroke-width="2" stroke-dasharray="4 4"/>'
        self.svg(lines)
        for start, end, text, row, *kind in spans:
            mark = 'mark' in kind
            y = base - (row + 1) * 66
            self.box(at(start) + 2, y, at(end) - at(start) - 4, 54, self.text(text), size=self.spec.get('size', 15), radius=8,
                     fill=SOFT, stroke=ORANGE if mark else '#b9cbe4', line=4 if mark else 2)
        for p, date, text, *kind in points:
            mark = 'mark' in kind
            self.parts.append(f'<div style="position:absolute;left:{at(p) - 9}px;top:{base - 9}px;width:18px;height:18px;border-radius:50%;'
                              f'background:{ORANGE if mark else BLUE};border:3px solid #fff;box-sizing:border-box"></div>')
            down = 0 if 'low' not in kind else 62
            self.label(at(p), base + 16 + down, self.spec.get('wide', 170), f'<b style="color:{ORANGE if mark else NAVY}">{self.text(date)}</b><br>{self.text(text)}',
                       size=15, anchor='-50%,0')

    def bars(self):
        """rows: [[name, number, text]]: how much fits, as bars of that length."""
        top = max(r[1] for r in self.spec['rows'])
        self.height = len(self.spec['rows']) * 96 + 20
        for i, (name, number, text) in enumerate(self.spec['rows']):
            y = 20 + i * 96
            self.box(20, y, 150, 64, self.text(name), fill=NAVY, stroke=NAVY, color='#fff')
            self.box(185, y, int(780 * number / top), 64, self.text(text), fill=SOFT, stroke='#b9cbe4')

    def segments(self):
        """parts: [[characters, text, kind?]]: a number cut into pieces that mean something."""
        parts = self.spec['parts']
        one = (WIDTH - 60 - 14 * (len(parts) - 1)) / sum(max(len(p[0]), 3) for p in parts)
        self.height, x = 170, 30
        for chars, text, *kind in parts:
            w = one * max(len(chars), 3)
            self.box(x, 20, w, 84, html.escape(chars), size=38, weight=700, stroke=ORANGE if kind else '#b9cbe4', fill=SOFT, line=4 if kind else 2)
            self.label(x + w / 2, 118, w + 10, self.text(text), size=16, anchor='-50%,0')
            x += w + 14

    def signs(self):
        """rows: [[name, characters]]: which characters belong to a set."""
        self.height, y = 0, 14
        for name, chars in self.spec['rows']:
            signs = chars.split(' ')
            lines = (len(signs) - 1) // 22 + 1
            self.label(20, y, 900, f'<b style="color:{NAVY}">{self.text(name)}</b>', anchor='0,0')
            for i, sign in enumerate(signs):
                self.box(20 + i % 22 * 43.6, y + 28 + i // 22 * 42, 38, 36, html.escape(sign), size=18, radius=6, line=1, fill=SOFT)
            y += 28 + lines * 42 + 16
        self.height = y

    def live(self):
        """The two screens of a live session: the question with the answers so far, and the phone of a participant."""
        self.height = 430
        self.label(330, 12, 560, f'<b style="color:{NAVY}">{self.text(self.spec["host"])}</b>', anchor='-50%,0', size=17)
        self.label(835, 12, 300, f'<b style="color:{NAVY}">{self.text(self.spec["guest"])}</b>', anchor='-50%,0', size=17)
        self.box(20, 50, 620, 350, '', line=5, stroke=NAVY)
        self.label(330, 74, 560, self.text(self.spec['question']), color=NAVY, size=22, weight=600, anchor='-50%,0')
        for i, (name, votes) in enumerate(self.spec['answers']):
            tall = votes * 15
            self.box(95 + i * 170, 340 - tall, 110, tall, str(votes), fill=BLUE, stroke=BLUE, color='#fff', radius=6)
            self.label(150 + i * 170, 350, 165, self.text(name), anchor='-50%,0', size=16)
        self.box(730, 50, 210, 350, '', line=5, stroke=NAVY, radius=28)
        self.label(835, 78, 180, self.text(self.spec['question']), color=NAVY, size=16, weight=600, anchor='-50%,0')
        for i, (name, _votes) in enumerate(self.spec['answers']):
            self.box(752, 170 + i * 66, 166, 50, self.text(name), size=15, radius=10, **({'stroke': ORANGE, 'line': 4} if i == 0 else {}))

    def page(self):
        getattr(self, self.spec['kind'])()
        return ('<!doctype html><meta charset="utf-8"><style>*{box-sizing:border-box}body{margin:0;background:#fff;font-family:Ubuntu,"Helvetica Neue",Arial,sans-serif}'
                '.b{position:absolute;display:flex;align-items:center;text-align:center;padding:4px 8px;line-height:1.2}.l{position:absolute;text-align:center;line-height:1.35}'
                f'</style><main style="position:relative;width:{WIDTH}px;height:{self.height}px;margin:16px">' + ''.join(self.parts) + '</main>')


def main():
    args = argparse.ArgumentParser()
    args.add_argument('ids', nargs='*')
    args.add_argument('--lang', default=','.join(LANGS))
    args = args.parse_args()
    specs = yaml.safe_load((HERE / 'diagrams.yml').read_text('utf8'))
    with tempfile.TemporaryDirectory() as tmp:
        jobs = []
        for name, spec in specs.items():
            if args.ids and name not in args.ids:
                continue
            for lang in args.lang.split(','):
                source = Path(tmp) / f'{name}.{lang}.html'
                source.write_text(Drawing(spec, lang).page(), 'utf8')
                jobs.append([str(source), str(source.with_suffix('.png')), name, lang])
        subprocess.run(['node', str(HERE / 'lib/pages.cjs')], input=json.dumps(jobs), text=True, check=True, env=chromium.environment())
        for _source, png, name, lang in jobs:
            target = OUT / name.split('-')[0] / (f'{name}.webp' if lang == 'en' else f'{name}.{lang}.webp')
            target.parent.mkdir(parents=True, exist_ok=True)
            Image.open(png).convert('RGB').save(target, 'WEBP', quality=90, method=6)
            print(lang, target.relative_to(OUT.parent.parent))


if __name__ == '__main__':
    sys.exit(main())
