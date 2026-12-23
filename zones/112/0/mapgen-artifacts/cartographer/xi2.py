# ximap with a tolerant date stamp: the tiled texture has no texturemap.field.webp, which crashes ximap.when().
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ximap
w = ximap.when
ximap.when = lambda p: w(p) if os.path.exists(p) else 'tiled'
sys.exit(ximap.main())
