#!/usr/bin/env python3
"""Rebuild many stories, several at the same time.

    demo/run_many.py --langs en,hu --jobs 4 [--log DIR] [--stories a,b] [options of run.sh]

One job is a base database in one language with all stories that share it; the databases are dropped afterwards.
The result of every run is kept in the log folder, a finished run is not repeated (delete its log for that).
"""
import argparse
import collections
import os
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ap = argparse.ArgumentParser()
ap.add_argument('--langs', default='en,hu,es,ro')
ap.add_argument('--jobs', type=int, default=4)
ap.add_argument('--log', default=os.path.expanduser('~/.cache/eyssen-docs-demo/queue'))
ap.add_argument('--stories', default='')
ap.add_argument('--skip', default='')
args, more = ap.parse_known_args()
if args.jobs > 5:
    sys.exit('At most five runs at the same time, see demo/README.md.')
log = Path(args.log)
log.mkdir(parents=True, exist_ok=True)
wanted, skipped = set(filter(None, args.stories.split(','))), set(args.skip.split(','))
bases = collections.OrderedDict()
for file in sorted((HERE / 'story').glob('*.yml')):
    if (not wanted or file.stem in wanted) and file.stem not in skipped:
        bases.setdefault(yaml.safe_load(file.read_text())['base'], []).append(file.stem)


def drop(name):
    subprocess.run(['docker', 'exec', os.environ.get('DEMO_PG_CONTAINER', 'postgres-18.1'), 'dropdb', '-U', 'postgres',
                    '--if-exists', '--force', name], capture_output=True)


def job(base, stories, lang):
    todo = [s for s in stories if not (log / f'{s}.{lang}.done').exists()]
    if not todo:
        return
    start = time.time()
    with open(log / f'base_{base}.{lang}.log', 'w') as out:
        built = subprocess.run([HERE / 'run.sh', 'base', todo[0], lang], stdout=out, stderr=out).returncode
    for story in todo if not built else []:
        file = log / f'{story}.{lang}.log'
        with open(file, 'w') as out:
            code = subprocess.run([HERE / 'run.sh', story, lang, *more], stdout=out, stderr=out).returncode
        text = file.read_text()
        failed = text.count('FAILED')
        if not code and not failed:
            file.rename(file.with_suffix('.done'))
        print(f'{lang} {story}: {"ok" if not code and not failed else f"exit {code}, {failed} failed"}, {time.time() - start:.0f} s', flush=True)
        drop(f'docdemo_{story}_{lang}')
    if built:
        print(f'{lang} base {base}: NOT BUILT', flush=True)
    drop(f'docdemo_base_{base}_{lang}')
    subprocess.run(['rm', '-rf', *(str(Path(os.environ.get('DEMO_DATA', os.path.expanduser('~/.cache/eyssen-docs-demo'))) / 'filestore' / n)
                                   for n in [f'docdemo_base_{base}_{lang}', *(f'docdemo_{s}_{lang}' for s in todo)])])


with ThreadPoolExecutor(args.jobs) as pool:
    for one in [pool.submit(job, b, s, lang) for lang in args.langs.split(',') for b, s in bases.items()]:
        one.result()
