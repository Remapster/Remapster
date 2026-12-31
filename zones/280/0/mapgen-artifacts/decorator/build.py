"""Fill the area groups of out/decor.svg. Run again after any change: it starts from the empty decor.svg."""
import json
import re

draw = open("drawing.svg").read()
stencils = json.load(open("style/stencils.json"))
stencils = stencils.get("stencils", stencils)


def pts(line_id):
    d = re.search(rf'id="{line_id}"[^>]* d="([^"]+)"', draw).group(1)
    return [tuple(map(int, p)) for p in re.findall(r"(-?\d+),(-?\d+)", d)]


def d(points, close=False):
    return "M" + " L".join(f"{x},{y}" for x, y in points) + (" Z" if close else "")


out = {k: [] for k in ("garden", "rock-passage", "cove", "grove", "coast", "far-land")}


def path(area, id_, layer, cls, points, close=True, extra=""):
    out[area].append(f'<path id="{id_}" data-layer="{layer}" class="{cls}"{extra} d="{d(points, close)}"/>')


def circle(area, id_, layer, cls, x, y, r):
    out[area].append(f'<circle id="{id_}" data-layer="{layer}" class="{cls}" cx="{x}" cy="{y}" r="{r}"/>')


def stencil(area, id_, name, x, y, k=1.0):
    s = stencils[name]
    (w, h), (ax, ay) = s["size_px"], s["anchor_px"]
    f = lambda v: f"{v:.1f}".rstrip("0").rstrip(".")
    out[area].append(f'<use id="{id_}" data-layer="decorations" href="#rm-{name}" x="{f(x - ax * k)}" y="{f(y - ay * k)}" '
                     f'width="{f(w * k)}" height="{f(h * k)}"/>')


# Coast where the data has no ground: the south edge of the forest scenery, y about 866
west = [(0, 872), (58, 864), (120, 876), (196, 868), (262, 880), (330, 868), (392, 874), (436, 892), (456, 924), (446, 960), (452, 994)]
east = [(1316, 1088), (1326, 1040), (1314, 984), (1330, 926), (1372, 886), (1440, 874), (1520, 882), (1606, 866), (1700, 878), (1796, 866), (1890, 880), (1974, 866), (2048, 872)]
path("coast", "coast.west", "decorations", "rm-s-decoration", west, False, ' data-unreached="1"')
path("coast", "coast.east", "decorations", "rm-s-decoration", east, False, ' data-unreached="1"')

sea = (west + pts("wall-2")[:-1] + pts("wall-tbe224")[::-1][1:] + pts("wall-te3f87")[1:] + pts("wall-tdff3c")[1:]
       + east[1:] + pts("wall-t6eb28")[::-1] + [(0, 2048)] + pts("wall-t855ec")[::-1])
path("coast", "water.sea", "water", "rm-f-water", sea)

# Rocks that stand in the sea before the beach
path("coast", "rock.sea-west", "decorations", "rm-s-detail", [(860, 1236), (872, 1226), (892, 1224), (906, 1220), (920, 1230), (928, 1244), (925, 1258), (938, 1272), (936, 1292), (920, 1302), (908, 1312), (888, 1304), (872, 1306), (854, 1290), (858, 1276), (846, 1262), (850, 1246)], True, ' data-unreached="1"')
path("coast", "rock.sea-east", "decorations", "rm-s-detail", [(974, 1212), (984, 1204), (998, 1207), (1010, 1216), (1006, 1228), (1008, 1238), (992, 1245), (978, 1240), (971, 1228)], True, ' data-unreached="1"')

# Pond, its rock and lily pads
path("garden", "water.pond", "water", "rm-f-pond", pts("wall-t482d9"))
path("garden", "pond.rock", "decorations", "rm-f-paper rm-s-detail", [(928, 734), (938, 728), (949, 733), (951, 745), (942, 753), (930, 746)])
for n, (x, y, r) in enumerate([(916, 715, 8), (909, 729, 5), (955, 767, 10), (984, 749, 6), (985, 760, 4)], 1):
    circle("garden", f"pond.pad-{n}", "decorations", "rm-f-vegetation rm-s-detail", x, y, r)

# Furrows
for n, y in enumerate((816, 848, 880), 1):
    out["garden"].append(f'<rect id="furrow-{n}" data-layer="landmarks" class="rm-f-vegetation rm-s-decoration" x="1034" y="{y - 7}" width="70" height="14" rx="3"/>')

# Boulder and wooden platform
path("garden", "ore-boulder", "landmarks", "rm-f-paper rm-s-building", [(1059, 701), (1074, 698), (1086, 702), (1098, 713), (1098, 723), (1088, 724), (1074, 718), (1064, 710)])
path("garden", "platform", "landmarks", "rm-f-paper rm-s-decoration", [(1034, 707), (1047, 698), (1083, 737), (1073, 747)])
path("garden", "platform.plank-1", "decorations", "rm-s-detail", [(1044, 717), (1056, 708)], False)
path("garden", "platform.plank-2", "decorations", "rm-s-detail", [(1063, 737), (1074, 727)], False)

# Parasol, crate and barrel on the beach
X, Y = 1080, 968
hexa = [(X, Y - 17), (X + 15, Y - 9), (X + 15, Y + 9), (X, Y + 17), (X - 15, Y + 9), (X - 15, Y - 9)]
path("garden", "parasol", "landmarks", "rm-f-paper rm-s-decoration", hexa)
for n in range(3):
    path("garden", f"parasol.rib-{n + 1}", "decorations", "rm-s-detail", [hexa[n], hexa[n + 3]], False)
out["garden"].append('<rect id="beach-crate" data-layer="landmarks" class="rm-f-paper rm-s-decoration" x="1099" y="961" width="12" height="15"/>')
circle("garden", "beach-barrel", "landmarks", "rm-f-paper rm-s-decoration", 1100, 952, 4)

# Tree ferns on the lawn: 897,817, 870,846 and 884,878 in the data
for n, (x, y, k) in enumerate([(900, 817, .92), (878, 848, .9), (892, 884, .95)], 1):
    stencil("garden", f"lawn-palm-{n}", "palm", x, y, k)

# Stones in the dry stream bed
for n, (x, y, r) in enumerate([(924, 616, 4), (938, 631, 5), (936, 650, 4), (940, 666, 5)], 1):
    circle("grove", f"stream-stone-{n}", "decorations", "rm-f-paper rm-s-detail", x, y, r)

# Trees on the raised ground, where the 3D view has them
palms = [(1240, 530), (1050, 600), (681, 837), (1345, 860), (1257, 836), (858, 672), (789, 732), (985, 612), (771, 484), (600, 900), (724, 1070), (1262, 1010)]
trees = [(705, 925), (1000, 520), (1250, 640), (1158, 440), (1066, 440), (600, 1165), (1310, 1160), (660, 1070), (806, 590), (690, 600), (1200, 735), (1240, 930)]
for n, (x, y) in enumerate(palms, 1):
    stencil("grove", f"palm-{n}", "palm", x, y, (1, 1.08, .94)[n % 3])
for n, (x, y) in enumerate(trees, 1):
    stencil("grove", f"tree-{n}", "tree", x, y, (1.06, .95, 1)[n % 3])

# The forest round the garden (scenery) and the woods of the far land
W = ' data-tree="tree"'
path("grove", "wood.west", "decorations", "rm-s-wood", [(110, 600), (170, 520), (280, 510), (330, 420), (440, 390), (560, 430), (600, 520), (570, 620), (590, 720), (530, 790), (440, 780), (360, 832), (230, 836), (180, 780), (104, 740)], True, W)
path("grove", "wood.east", "decorations", "rm-s-wood", [(1440, 440), (1540, 390), (1660, 420), (1710, 510), (1820, 530), (1900, 600), (1944, 720), (1890, 790), (1810, 780), (1720, 834), (1580, 838), (1530, 780), (1450, 790), (1410, 690), (1450, 580), (1412, 510)], True, W)
path("grove", "wood.north", "decorations", "rm-s-wood", [(600, 340), (570, 260), (650, 200), (760, 210), (850, 150), (980, 170), (1090, 130), (1200, 180), (1320, 190), (1420, 270), (1390, 350), (1280, 330), (1190, 370), (1080, 330), (960, 350), (860, 320), (740, 370)], True, W)
path("far-land", "wood.far-west", "decorations", "rm-s-wood", [(84, 1330), (120, 1370), (150, 1440), (172, 1490), (130, 1560), (84, 1620)], True, W)
path("far-land", "wood.far-east", "decorations", "rm-s-wood", [(1846, 1780), (1900, 1740), (1966, 1716), (1966, 1964), (1880, 1964), (1886, 1900), (1860, 1850)], True, W)

svg = open("decor.svg").read()
for area, items in out.items():
    svg = re.sub(rf'(<g id="{area}"[^>]*>\n)', lambda m: m.group(1) + "".join(i + "\n" for i in items), svg)
open("out/decor.svg", "w").write(svg)
