"""ximap with one fault worked round: when() fails on texturemap.<layer>.webp when the texture is in tiles."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ximap
_w = ximap.when
def when(p):
    if not os.path.exists(p):
        p = os.path.splitext(p)[0] + '.json'
    return _w(p)
ximap.when = when
sys.exit(ximap.main())
