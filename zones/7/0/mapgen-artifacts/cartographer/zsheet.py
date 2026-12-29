# sheet of the gas gaps cut out of a crop of the finished map: crop file, its left and top px, its zoom
import sys
from PIL import Image, ImageDraw
W = [(695, 888), (696, 983), (699, 1050), (808, 1129), (808, 1159), (776, 1194), (754, 956)]
E = [(1386, 998), (1400, 1000), (1220, 1042), (1315, 974), (1303, 967), (1429, 1160), (1234, 1219), (1323, 1224), (1225, 1255)]
S = Image.new('RGB', (1600, 1600))
n = 0
for f, x0, y0, z, pts in (('views/map-560-770-880-1280-x6.png', 560, 770, 6, W), ('views/map-1190-930-1450-1280-x6.png', 1190, 930, 6, E)):
    im = Image.open(f).convert('RGB')
    for x, y in pts:
        c = im.crop(((x - 16 - x0) * z, (y - 16 - y0) * z, (x + 16 - x0) * z, (y + 16 - y0) * z)).resize((396, 396))
        d = ImageDraw.Draw(c)
        d.line([(192, 198), (204, 198)], fill='red', width=2)
        d.line([(198, 192), (198, 204)], fill='red', width=2)
        d.text((5, 5), f'{x},{y}', fill='blue')
        S.paste(c, (n % 4 * 400, n // 4 * 400))
        n += 1
S.save('scratch/zs.png')
