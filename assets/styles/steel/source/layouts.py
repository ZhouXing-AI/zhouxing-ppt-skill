# -*- coding: utf-8 -*-
"""Loads the Steel page engine in source/layouts/ (steel_core, steel_a, steel_b, steel_c, steel_make). You write source/pages.json only."""
import importlib, os, sys
def make(project):
    here = os.path.join(str(project), 'source', 'layouts')
    for name in [m for m in sys.modules if m.startswith('steel_')]: del sys.modules[name]      # another project may have loaded its own copy
    sys.path.insert(0, here)
    try: return importlib.import_module('steel_make').make(project)
    finally: sys.path.remove(here)
