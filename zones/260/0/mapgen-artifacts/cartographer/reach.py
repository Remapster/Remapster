"""Walk from the paths over neighbouring raster px, for several climbs: how much of the terrace opens, and where."""
import numpy as np
from scipy import ndimage as nd
h = np.load('scratch/h.npy')[2500:5700, 2500:5650]
low = h < 0.8
known = h < 90
def flood(climb):
    cur = low.copy()
    for _ in range(4000):
        new = cur.copy()
        for ax, d in ((0, 1), (0, -1), (1, 1), (1, -1)):
            s = np.roll(cur, d, ax); hs = np.roll(h, d, ax)
            new |= s & known & (np.abs(h - hs) <= climb)
        if (new == cur).all():
            break
        cur = new
    return cur
band = known & ~low
for c in (0.5, 0.7, 0.8, 0.95, 1.05):
    f = flood(c)
    print(c, 'yalm2 of terrace/hill reached', round((f & ~low).sum() / 10.24), 'of', round(band.sum() / 10.24),
          'under 5.6:', round((f & ~low & (h < 5.6)).sum() / (band & (h < 5.6)).sum(), 2),
          'over 6.6:', round((f & (h > 6.6)).sum() / (band & (h > 6.6)).sum(), 2))
    np.save('scratch/f%s.npy' % c, f)
