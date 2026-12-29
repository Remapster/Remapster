"""Heights: which level closes off the paths, and where the markers lie."""
import json, re
import numpy as np
from PIL import Image
from scipy import ndimage as nd

im = np.asarray(Image.open('heightmap.ground.webp').convert('RGBA'))
print(im.shape, im[3800, 4640], im[3800:3804, 4600:4660:10])
j = json.load(open('heightmap.ground.json'))['height']
known = im[..., 3] > 0
h = j['min'] + im[..., 0].astype(np.float32) * (j['max'] - j['min']) / 255
h[~known] = 99
np.save('scratch/h.npy', h)
pts = re.findall(r'^\| (\w+) \| \((\d+), (\d+)\) \|$', open('brief.md').read(), re.M)
for lev in (0.3, 0.6, 0.8, 1.0, 1.3, 2, 3):
    low = h < lev
    low[:, int(1404 * 4):] = False
    lab, n = nd.label(low)
    s = np.sort(np.bincount(lab.ravel())[1:])[::-1] / 10.24
    print(lev, n, s[:6].round())
low = h < 0.8
lab, n = nd.label(low)
for k, x, y in pts:
    x, y = int(x), int(y)
    d = nd.distance_transform_edt(~low[y*4-160:y*4+160, x*4-160:x*4+160])
    print(k, x, y, 'h %.1f' % h[y*4, x*4], 'px to floor %.1f' % (d[160, 160] / 4) if d.size else '')
g = np.abs(np.diff(h[::1], axis=1))
m = (h[:, 1:] < 40) & (h[:, :-1] < 40) & (g > 1.0) & (g < 2.0)
lo = np.minimum(h[:, 1:], h[:, :-1])[m]
print('step foot heights', np.histogram(lo, bins=np.arange(-6, 12, 1)))
