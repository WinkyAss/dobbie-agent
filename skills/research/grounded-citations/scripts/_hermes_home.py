"""Resolve DOBBIE_HOME for standalone skill scripts.

Skill scripts may run outside the dobbie process (system Python, nix env,
CI) where ``dobbie_constants`` is not importable.  This module provides the
same ``get_dobbie_home()`` contract without requiring it on ``sys.path``.

When ``dobbie_constants`` IS available it is used directly so profile
resolution and any future enhancements are picked up automatically.
"""

from __future__ import annotations

import os
from pathlib import Path

try:
    from dobbie_constants import get_dobbie_home as get_dobbie_home
except (ModuleNotFoundError, ImportError):

    def get_dobbie_home() -> Path:
        """Return the dobbie home directory (default: ``~/.dobbie``)."""
        val = os.environ.get("DOBBIE_HOME", "").strip()
        return Path(val) if val else Path.home() / ".dobbie"
