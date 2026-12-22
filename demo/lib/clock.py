"""Set the clock of this Odoo process to the story, without touching the product code."""
import datetime

import odoo.sql_db
from freezegun import freeze_time

_frozen = None


def move(moment):
    """Set the current time. It keeps ticking from there."""
    global _frozen
    if _frozen:
        _frozen.stop()
    _frozen = freeze_time(moment, tick=True)
    _frozen.start()


def _now(self):
    # The original asks PostgreSQL, whose clock is the real one.
    if self._now is None:
        self._now = datetime.datetime.utcnow()
    return self._now


def install(moment):
    odoo.sql_db.Cursor.now = _now
    move(moment)
