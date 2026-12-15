# -*- coding: utf-8 -*-
"""Quillmoor Cases - A3 (Marknaden). Laddar ritbiblioteken fran A1 (inomhus) och A2 (utomhus)
sa att de nya scenerna ritas med exakt samma verktyg, ramper och ljusmodell som de gamla.

   from ind import *    -> A1: Canvas, Ramp, relight, lit, floor_planks, lantern, finish ...
   from out import *    -> A2: Cv, Light, cobbles, bands + parts (window, plaster, beam_*, barrel ...)
"""
import importlib.util
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
PIX = os.path.dirname(HERE)
ROOT = os.path.abspath(os.path.join(HERE, '..', '..', '..'))
SCENES = os.path.join(ROOT, 'assets', 'scenes')
PREVIEW = os.path.join(ROOT, 'assets', '_preview')


def _load(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


if 'qm_a1_lib' not in sys.modules:
    _load('qm_a1_lib', os.path.join(PIX, 'a1', 'lib.py'))
    _old = sys.modules.get('lib')
    _a2 = _load('lib', os.path.join(PIX, 'a2', 'lib.py'))      # parts.py gor "from lib import *"
    _load('qm_a2_parts', os.path.join(PIX, 'a2', 'parts.py'))
    sys.modules['qm_a2_lib'] = _a2
    if _old is not None:
        sys.modules['lib'] = _old
    else:
        del sys.modules['lib']
