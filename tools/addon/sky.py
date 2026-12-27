"""The two background pictures of our theme midnight, stars.jpg and mist.jpg: clouds and stars out of random numbers alone, the same
bytes each time. The middle colour of each is the paper of its maps, so that it shows as it is there.

    uv run --with-requirements tools/addon/requirements.txt python -m tools.addon.sky [FOLDER]"""
import io
import os
import sys

import numpy as np
from PIL import Image

FOLDER = 'addons/remapster2/themes/midnight/midnight/pictures'
SIDE = 1024
STARS_PAPER, MIST_PAPER = (0x16, 0x1b, 0x33), (0x1d, 0x16, 0x30)   # paper in map.toml and in map-dynamis.toml
EDGE = 4                                                              # how far a star shines, in pixels


def clouds(rng, blur):
    """Noise from 0 to 1 whose large waves are the strongest. It goes on at the edges as at the other side."""
    waves = np.fft.fft2(rng.normal(size=(SIDE, SIDE)))
    far = np.hypot(*np.meshgrid(np.fft.fftfreq(SIDE), np.fft.fftfreq(SIDE)))
    noise = np.fft.ifft2(waves / (far + blur) ** 1.7).real
    noise -= noise.min()
    return (noise / noise.max())[..., None]


def packed(picture, middle):
    for _ in range(30):   # what is cut off at 0 moves the middle again
        picture = np.clip(picture + (np.array(middle) - np.clip(picture, 0, 255).mean((0, 1))), 0, 255)
    out = io.BytesIO()
    Image.fromarray(np.uint8(np.round(picture))).save(out, 'JPEG', quality=85, optimize=True, subsampling=0)
    return out.getvalue()


def make():
    """{name: its bytes}"""
    rng = np.random.default_rng(7)
    blue, violet = clouds(rng, .004), clouds(rng, .006)
    sky = np.array([14, 18, 38.]) + blue ** 2 * np.array([20, 30, 60]) + violet ** 3 * np.array([45, 10, 50])
    light, near = np.zeros((SIDE, SIDE)), np.mgrid[-EDGE:EDGE + 1, -EDGE:EDGE + 1]
    for count, size, most in ((900, 0, 150), (160, 1, 230), (30, 2, 255)):
        for x, y in rng.integers(EDGE, SIDE - EDGE, (count, 2)):
            star = most * rng.uniform(.4, 1) * np.exp(-(near ** 2).sum(0) / (2 * (.6 + .5 * size) ** 2))
            here = light[y - EDGE:y + EDGE + 1, x - EDGE:x + EDGE + 1]
            here[:] = np.maximum(here, star)
    sky = sky + light[..., None] * np.array([.9, .95, 1]) * (1 - sky / 255)
    bright, dark = clouds(rng, .005), clouds(rng, .004)
    mist = np.array([20, 14, 36.]) + bright ** 2 * np.array([70, 40, 80]) - dark * np.array([10, 5, 0])
    return {'stars.jpg': packed(sky, STARS_PAPER), 'mist.jpg': packed(mist, MIST_PAPER)}


if __name__ == '__main__':
    to = sys.argv[1] if len(sys.argv) > 1 else FOLDER
    for name, data in make().items():
        with open(os.path.join(to, name), 'wb') as fh:
            fh.write(data)
