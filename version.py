"""Single source of truth for the project's version number.

Every other module or document that needs the version imports
``__version__`` from here rather than hardcoding it, so a release
requires exactly one edit.

Versioning follows Semantic Versioning 2.0.0 (https://semver.org/):
given MAJOR.MINOR.PATCH, increment MAJOR for incompatible changes,
MINOR for backward-compatible functionality, and PATCH for
backward-compatible bug fixes.
"""

from __future__ import annotations

__version__: str = "1.0.0"
