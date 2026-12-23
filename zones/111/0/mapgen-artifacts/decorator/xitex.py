"""ximap with one fix: the source stamp of a tiled raster (its untiled file name does not exist) must not crash."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ximap
_when = ximap.when
def when(path):
    try:
        return _when(path)
    except FileNotFoundError:
        return 'tiled raster'
ximap.when = when
sys.exit(ximap.main())
