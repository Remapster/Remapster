"""Builds out/decor.svg from the placed empty decor.svg and the water cuts of drawing.svg."""
import re

drawing = open('drawing.svg').read()
floor = re.search(r'id="floor-1"[^>]*? d="([^"]*)"', drawing).group(1)
subs = [p.strip() for p in re.findall(r'M[^Z]*Z?', floor)]


def hole(start):
    found = [p for p in subs if p.startswith(start + ' ')]
    assert len(found) == 1, (start, len(found))
    return found[0]


shapes = {}


def add(area, text):
    shapes.setdefault(area, []).append(text)


def water(area, name, start):
    d = hole(start)
    add(area, f'<path id="water.{name}" data-layer="water" class="rm-f-pond" d="{d}"/>')
    add(area, f'<path id="water-edge.{name}" data-layer="water" class="rm-s-water_edge" d="{d}"/>')


water('pond-court', 'pond', 'M783,819')
water('southwest-court', 'creek-f8-north', 'M753,1034')
water('southwest-court', 'creek-f8-south', 'M711,1073')
water('middle-court', 'creek-i8-west', 'M1106,1004')
water('middle-court', 'creek-i8-east', 'M1138,1070')
water('southeast-court', 'creek-k9-south', 'M1299,1166')
# The north creek of K-9 runs into the wall in the corner, so it is no hole of its own.
CREEK = ('M1407,1056 L1400,1060 L1383,1058 L1376,1062 L1368,1059 L1356,1063 L1345,1073 L1339,1081 '
         'L1338,1089 L1341,1096 L1343,1098 L1350,1099 L1354,1101 L1364,1111 L1366,1116 L1365,1123 '
         'L1360,1131 L1356,1137 L1351,1141 L1348,1146 L1361,1146 L1365,1144 L1367,1136 L1371,1130 '
         'L1371,1110 L1367,1104 L1366,1097 L1363,1095 L1355,1095 L1351,1092 L1351,1089 L1352,1083 '
         'L1360,1076 L1374,1073 L1381,1073 L1390,1081 L1398,1081 L1404,1076 L1406,1066 L1410,1061')
add('southeast-court', f'<path id="water.creek-k9-north" data-layer="water" class="rm-f-pond" d="{CREEK} L1411,1058Z"/>')
add('southeast-court', f'<path id="water-edge.creek-k9-north" data-layer="water" class="rm-s-water_edge" d="{CREEK}"/>')
# The pool at E-8: the wall is its far bank, the edge is only on the floor's side.
SHORE = 'M558,1054 L562,1050 L571,1047 L575,1050 L576,1056 L573,1064 L578,1072 L579,1076'
add('west-tunnels', f'<path id="water.pool-e8" data-layer="water" class="rm-f-pond" '
    f'd="{SHORE} L566,1075 L563,1073 L556,1058Z"/>')
add('west-tunnels', f'<path id="water-edge.pool-e8" data-layer="water" class="rm-s-water_edge" d="{SHORE}"/>')


def house(area, name, front, back, dome):
    add(area, f'<path id="house.{name}" data-layer="landmarks" class="rm-f-paper rm-s-building" d="{front} {back}Z"/>')
    add(area, f'<circle id="house-dome.{name}" data-layer="landmarks" class="rm-s-decoration" '
        f'cx="{dome[0]}" cy="{dome[1]}" r="6"/>')


house('southwest-court', 'f8', 'M748,976 L754,976 L759,980 L767,983 L777,980 L784,976 L787,976',
      'C787,964 779,957 767,957 C756,957 748,964 748,976', (767, 969))
house('southwest-court', 'f9', 'M685,1137 L692,1132 L700,1129 L710,1130 L719,1137 L723,1137',
      'C723,1148 715,1155 704,1155 C693,1155 685,1148 685,1137', (704, 1143))
house('middle-court', 'h8', 'M1069,976 L1071,976 L1077,980 L1087,983 L1107,976',
      'C1107,964 1100,957 1088,957 C1076,957 1069,964 1069,976', (1088, 969))
house('middle-court', 'h9', 'M1069,1200 L1071,1200 L1076,1196 L1087,1193 L1099,1196 L1108,1200',
      'C1108,1211 1100,1218 1088,1218 C1077,1218 1069,1211 1069,1200', (1088, 1206))
house('middle-court', 'j8', 'M1232,1037 L1229,1041 L1225,1054 L1227,1067 L1234,1074',
      'C1245,1074 1251,1067 1251,1056 C1251,1044 1244,1037 1232,1037', (1239, 1056))

for area, name, wall, crease in (
        ('middle-court', 'i8', 'wall-92', 'M1149,1050 L1152,1055 L1150,1060 M1152,1055 L1159,1054'),
        ('southeast-court', 'k9', 'wall-93', 'M1344,1112 L1342,1118 L1345,1124 M1342,1118 L1337,1123')):
    tag = re.search(rf'<path id="{wall}"[^>]*>', drawing).group(0)
    d = re.search(r' d="([^"]*)"', tag).group(1).rstrip('Z')
    add(area, f'<path id="rock.{name}" data-layer="landmarks" class="rm-f-rock" d="{d}Z"/>')
    add(area, f'<path id="rock-crease.{name}" data-layer="landmarks" class="rm-s-decoration" d="{crease}"/>')

# One-way drops across the tunnels: x, y on the ledge, the way the arrow points (0 east, clockwise).
DROPS = (
    ('northwest-tunnels', 'c4', 384, 543, 90),
    ('west-tunnels', 'e9', 576, 1182, 270),
    ('west-tunnels', 'g9-north', 897, 1122, 270),
    ('west-tunnels', 'g9-south', 897, 1186, 0),
    ('east-tunnels', 'i10', 1150, 1246, 0),
    ('east-tunnels', 'j11', 1219, 1384, 90),
    ('east-tunnels', 'k11', 1410, 1374, 270),
    ('west-tunnels', 'g8', 875, 993, 0),
    ('west-tunnels', 'h8', 1023, 982, 274),
    ('east-tunnels', 'i8', 1152, 968, 90),
    ('east-tunnels', 'k9', 1429, 1119, 180),
)
MIRRORED = {'h8'}  # bowed to the other side, so that it stays in the tunnel
for area, name, x, y, turn in DROPS:
    flip = f' translate(0 {2 * y}) scale(1 -1)' if name in MIRRORED else ''
    add(area, f'<use id="drop.{name}" data-layer="decorations" href="#rm-one-way" x="{x - 44}" y="{y - 21}" '
        f'width="112" height="40" transform="rotate({turn} {x} {y}){flip}"/>')

out = re.sub(r'(<g id="[^"]*" data-name="[^"]*">\n).*?(</g>)', r'\1\2', open('decor.svg').read(), flags=re.S)
for area, items in shapes.items():
    head = re.search(rf'<g id="{area}"[^>]*>\n', out).group(0)
    out = out.replace(head, head + '\n'.join(items) + '\n')
open('out/decor.svg', 'w').write(out)
import math
for area, name, x, y, turn in DROPS:
    m = -1 if name in MIRRORED else 1
    c, n = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    print(name, *[(round(x + a * c - m * b * n), round(y + a * n + m * b * c)) for a, b in ((-36, 4), (-20, 0), (0, -2), (30, -3), (60, 3))])
print(sum(map(len, shapes.values())), 'shapes')
