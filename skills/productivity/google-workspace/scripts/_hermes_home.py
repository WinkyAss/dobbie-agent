"""Resolve DOBBIE_HOME for standalone skill scripts.

Skill scripts may run outside the dobbie process (e.g. system Python,
nix env, CI) where ``dobbie_constants`` is not importable.  This module
provides the same ``get_dobbie_home()`` and ``display_dobbie_home()``
contracts as ``dobbie_constants`` without requiring it on ``sys.path``.

When ``dobbie_constants`` IS available it is used directly so that any
future enhancements (profile resolution, Docker detection, etc.) are
picked up automatically.  The fallback path replicates the core logic
from ``dobbie_constants.py`` using only the stdlib.

All scripts under ``google-workspace/scripts/`` should import from here
instead of duplicating the ``DOBBIE_HOME = Path(os.getenv(...))`` pattern.
"""

from __future__ import annotations

import os
from pathlib import Path

try:
    from dobbie_constants import display_dobbie_home as display_dobbie_home
    from dobbie_constants import get_dobbie_home as get_dobbie_home
except (ModuleNotFoundError, ImportError):

    def get_dobbie_home() -> Path:
        """Return the dobbie home directory (default: ~/.dobbie).

        Mirrors ``dobbie_constants.get_dobbie_home()``."""
        val = os.environ.get("DOBBIE_HOME", "").strip()
        return Path(val) if val else Path.home() / ".dobbie"

    def display_dobbie_home() -> str:
        """Return a user-friendly ``~/``-shortened display string.

        Mirrors ``dobbie_constants.display_dobbie_home()``."""
        home = get_dobbie_home()
        try:
            return "~/" + str(home.relative_to(Path.home()))
        except ValueError:
            return str(home)
