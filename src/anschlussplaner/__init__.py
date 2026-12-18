"""Anschlussplaner engineering core."""
import os as _os

# Settings were called GRIDFORM_* before the project was renamed; keep them working.
for _k, _v in list(_os.environ.items()):
    if _k.startswith('GRIDFORM_'):
        _os.environ.setdefault('ANSCHLUSSPLANER_' + _k[len('GRIDFORM_'):], _v)

__version__ = "0.8.0"
