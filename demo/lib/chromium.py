"""Where the browser is. Set DEMO_PLAYWRIGHT and DEMO_CHROMIUM when it is somewhere else."""
import glob
import os


def environment():
    env = dict(os.environ)
    env.setdefault('DEMO_PLAYWRIGHT', next(iter(glob.glob(
        os.path.expanduser('~/.npm/_npx/*/node_modules/playwright'))), ''))
    env.setdefault('DEMO_CHROMIUM', next(iter(sorted(glob.glob(os.path.expanduser(
        '~/Library/Caches/ms-playwright/chromium-*/chrome-mac-arm64/*.app/Contents/MacOS/*')), reverse=True)), ''))
    return env
