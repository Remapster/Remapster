"""Where the edge of the path floor (under 0.8 yalm) has no step over the climb."""
import numpy as np
from scipy import ndimage as nd
h = np.load('scratch/h.npy')
low = h < 0.8
low[:, 1396*4:] = False
known = h < 90
# rise within 3 raster px (0.75 px of the map, about 0.9 yalm) across the edge
mx = nd.maximum_filter(np.where(known, h, -99), 5)
mn = nd.minimum_filter(h, 5)
edge = low & nd.binary_dilation(known & ~low)
soft = edge & (mx - mn < 1.1)
hard = edge & ~soft
print('edge', edge.sum(), 'soft', soft.sum())
lab, n = nd.label(nd.binary_dilation(soft, iterations=6))
for i, s in enumerate(nd.find_objects(lab), 1):
    c = (soft[s] & (lab[s] == i)).sum()
    if c >= 12:
        print('soft edge %3d px, box %d %d %d %d, rise %.1f' % (c/4, s[1].start/4, s[0].start/4, s[1].stop/4, s[0].stop/4, (mx-mn)[s][soft[s]].max()))
