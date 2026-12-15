# -*- coding: utf-8 -*-
"""C3: gemensamt. Lanar rit-motorerna fran C1 (pal.render, foremal 24x24) och C2 (px.sprite/icon16, 16x16)
utan att andra dem och utan att skriva .pyc i deras mappar."""
import os, sys
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.normpath(os.path.join(HERE, '..', '..', '..'))
if HERE in sys.path:
    sys.path.remove(HERE)
sys.path.insert(0, HERE)        # C3:s egna icons.py/trophies.py ska vinna over C2:s
for d in ('c1', 'c2'):
    sys.path.append(os.path.normpath(os.path.join(HERE, '..', d)))

import pal            # noqa: E402  (C1)
import px             # noqa: E402  (C2)

ASSETS = os.path.join(ROOT, 'assets')
ITEMS = os.path.join(ASSETS, 'items')
UI = os.path.join(ASSETS, 'ui')
PREVIEW = os.path.join(ASSETS, '_preview')
DARK = (0x26, 0x25, 0x44)
LIGHT = (0xb5, 0x9f, 0x78)
