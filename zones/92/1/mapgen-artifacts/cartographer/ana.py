"""Contours of the fort trim (bank of the sunken ways, rim) and how steep the bank is along them."""
import sys, json
sys.path.insert(0, '.')
import numpy as np, measure
from scipy import ndimage as nd
from PIL import Image, ImageDraw
U0, V0, U1, V1 = 440, 640, 1620, 1480
f, k, o = None, None, None
r = measure.heights('fort', U0, V0, U1, V1)
print(type(r), [getattr(x, 'shape', x) for x in r] if isinstance(r, tuple) else r.shape)
f = r[0] if isinstance(r, tuple) else r
k = f.shape[1] / (U1 - U0)
print('k', k, np.nanmin(f), np.nanmax(f))
np.save('scratch/h.npy', f)
g = np.where(np.isnan(f), 12, f)
s = nd.gaussian_filter(np.clip(g, -2, 6), 1.5)
gy, gx = np.gradient(s, 1 / k / 1.6)
sl = np.degrees(np.arctan(np.hypot(gx, gy)))
Z = 1
im = np.zeros(f.shape + (3,), np.uint8)
im[...] = np.clip((g[..., None] + 2) * 25, 0, 220)
im[(sl > 35) & (g < 5.6)] = (90, 90, 200)
im[(sl > 45) & (g < 5.6)] = (230, 160, 0)
im[(sl > 55) & (g < 5.6)] = (230, 0, 0)
Image.fromarray(im).save('scratch/slope.png')
print(im.shape)
