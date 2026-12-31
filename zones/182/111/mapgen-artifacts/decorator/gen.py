"""Writes the decor of 182/111 into out/decor.svg, from the empty decor.svg."""
import pathlib
R = pathlib.Path(__file__).resolve().parent.parent
G = {k: [] for k in ["terraces","terrace-j5","terrace-g6","terrace-j7","terrace-g8","terrace-j9","terrace-g10","terrace-j11"]}
n = [0]
def stair(g, x1, y1, x2, y2):
    n[0] += 1
    G[g].append(f'<path id="stair-{n[0]}" class="rm-s-stair" data-layer="stairs" d="M{x1},{y1} L{x2},{y2}"/>')
for y in (707, 835, 963, 1091, 1219, 1347):
    for x in range(1035, 1151, 5):
        stair("terraces", x, y+2, x, y+24)
for x, a, b in ((1131,581,587),(1136,581,591),(1141,581,597),(1146,581,603)): stair("terrace-j5", x, a, x, b)
for x, a, b in ((1422,1349,1371),(1427,1349,1371),(1432,1360,1371),(1437,1363,1371)): stair("terrace-j11", x, a, x, b)
for y, a, b in ((1143,697,705),(1148,697,709),(1153,697,719),(1158,697,719)): stair("terrace-g10", a, y, b, y)
def poly(g, i, pts, cls="rm-f-paper rm-s-building", layer="landmarks", close=True):
    d = "M" + " L".join(f"{x},{y}" for x, y in pts) + (" Z" if close else "")
    G[g].append(f'<path id="{i}" class="{cls}" data-layer="{layer}" d="{d}"/>')
for i, p in {"n":[(1284,579),(1274,572),(1284,554),(1294,572)], "ne":[(1338,602),(1340,586),(1356,584),(1354,600)],
  "e":[(1361,656),(1373,647),(1386,656),(1373,665)], "se":[(1338,710),(1340,726),(1356,728),(1354,712)],
  "s":[(1284,733),(1274,740),(1284,758),(1294,740)]}.items(): poly("terrace-j5", "spire-j5-"+i, p)
for i, p in {"n":[(770,707),(760,700),(770,682),(780,700)], "nw":[(716,730),(714,714),(698,712),(700,728)],
  "w":[(693,784),(681,775),(668,784),(681,793)], "sw":[(716,838),(714,854),(698,856),(700,840)],
  "s":[(770,861),(760,868),(770,886),(780,868)]}.items(): poly("terrace-g6", "spire-g6-"+i, p)
# fountain
W = "M812,1259 L861,1259 L874,1272 L874,1321 L861,1334 L812,1334 L799,1321 L799,1272 Z"
I = "M811,1257 L862,1257 L876,1271 L876,1322 L862,1336 L811,1336 L797,1322 L797,1271 Z"
O = "M805,1248 L868,1248 L885,1265 L885,1328 L868,1345 L805,1345 L788,1328 L788,1265 Z"
g = G["terrace-g10"]
g.append(f'<path id="water-fountain" class="rm-f-pond" data-layer="water" d="{W}"/>')
g.append(f'<path id="fountain-rim-fill" class="rm-f-paper" data-layer="landmarks" fill-rule="evenodd" d="{O} {I}"/>')
g.append(f'<path id="fountain-rim" class="rm-s-building" data-layer="landmarks" d="{O}"/>')
for i, (a, b) in {"nw":((794,1254),(809,1269)),"ne":((879,1254),(864,1269)),"sw":((794,1339),(809,1324)),"se":((879,1339),(864,1324))}.items():
    s = 1 if (b[0]-a[0])*(b[1]-a[1]) > 0 else -1
    q = [(a[0]+3,a[1]-3*s),(b[0]+3,b[1]-3*s),(b[0]-3,b[1]+3*s),(a[0]-3,a[1]+3*s)]
    poly("terrace-g10", "fountain-brace-"+i, q, "rm-f-paper rm-s-decoration")
poly("terrace-g10", "fountain-column", [(825,1285),(848,1285),(848,1308),(825,1308)])
poly("terrace-g10", "fountain-column-top", [(831,1291),(842,1291),(842,1302),(831,1302)], "rm-s-detail")
S = {"tree":(22,50,44,52), "bush-3":(16,23,32,25)}
def put(g, i, s, x, y, k=1.0, flip=False):
    ax, ay, w, h = (round(v*k, 1) for v in S[s])
    t = f' transform="translate({2*x} 0) scale(-1 1)"' if flip else ""
    G[g].append(f'<use id="{i}" href="#rm-{s}" data-layer="decorations" x="{round(x-ax,1)}" y="{round(y-ay,1)}" width="{w}" height="{h}"{t}/>')
put("terrace-g6","tree-g6","tree",841,850); put("terrace-g6","bush-g6","bush-3",867,858,.9)
put("terrace-j7","tree-j7-1","tree",1299,872,.92); put("terrace-j7","tree-j7-2","tree",1337,892,1,True); put("terrace-j7","tree-j7-3","tree",1298,943,1.05)
put("terrace-j7","bush-j7-1","bush-3",1309,899,.95); put("terrace-j7","bush-j7-2","bush-3",1272,949,1,True)
put("terrace-j9","tree-j9-1","tree",1342,1103); put("terrace-j9","tree-j9-2","tree",1428,1124,.95,True); put("terrace-j9","tree-j9-3","tree",1459,1189,1.05)
put("terrace-j9","bush-j9-1","bush-3",1317,1118,.95); put("terrace-j9","bush-j9-2","bush-3",1434,1200,1,True); put("terrace-j9","bush-j9-3","bush-3",1445,1233,.95)
put("terrace-g10","tree-e10-1","tree",719,1266); put("terrace-g10","tree-e10-2","tree",744,1330,1.05,True)
t = (R/"decor.svg").read_text()
for k, v in G.items():
    h = t.index(f'<g id="{k}"'); e = t.index("</g>", h)
    t = t[:e] + "".join(x+"\n" for x in v) + t[e:]
(R/"out/decor.svg").write_text(t)
