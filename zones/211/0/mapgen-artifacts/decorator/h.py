import json,PIL.Image as I
d=json.load(open('heightmap.cave.json'));print(d)
im=I.open('heightmap.cave.webp');print(im.mode,im.size)
for p in [(884,756),(884,730),(948,588),(948,560),(1116,652),(1140,652),(1028,908),(984,658),(1100,700),(1247,1118),(1022,1664),(1300,1560)]:print(p,im.getpixel(p))
