"""Warm lays its pages out by itself: build_deck.py calls make(project) on every build.
The layout code lives in source/layouts/ (warm_*.py); this file only loads it."""
import pathlib
import sys


def make(project):
    project = pathlib.Path(project).resolve()
    lib = str(project / 'source/layouts')
    for name in [k for k in sys.modules if k.startswith('warm_')]:
        del sys.modules[name]          # a fresh copy for every build: no state carried between decks
    sys.path.insert(0, lib)
    try:
        import warm_make
        return warm_make.make(project)
    finally:
        while lib in sys.path:
            sys.path.remove(lib)
