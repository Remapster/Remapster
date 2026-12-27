"""measure.py drops, with invalid input polygons repaired in memory (one in walkable.geojson crosses itself)."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import shapely, measure
u = shapely.union_all
shapely.union_all = lambda g, *a, **k: u(shapely.make_valid(list(g)), *a, **k)
sys.exit(measure.main(['drops', *sys.argv[1:]]))
