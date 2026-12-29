"""Writes out/drawing.svg for 66/5. usage: build.py [pocket]"""
import re
from shapely.geometry import LineString, Polygon, Point, MultiLineString
from shapely.ops import unary_union

def P(s):
    return [tuple(int(v) for v in p.split(',')) for p in s.split()]
def d(pts, close=False):
    return 'M' + ' L'.join('%d,%d' % p for p in pts) + (' Z' if close else '')

# outer edge: high shelves (-2) nobody reaches stay outside, the wall is the foot of their cliff
W1 = P("""806,962 801,944 801,938 804,934 819,931 826,933 841,933 848,936 854,935 857,938 861,948 859,954 860,968
864,971 868,969 869,956 876,947 879,938 876,931 876,918 873,909 875,893 867,880 868,872 870,869 883,866 890,869 902,869
907,864 904,860 887,859 880,856 873,856 867,845 869,838 868,820 871,810 882,803 884,797 880,784 870,774 870,755 867,745
870,742 883,739 896,742 916,743 917,752
920,758 920,771 909,784 906,790 905,797 908,806 917,816 920,829 920,842
917,848 919,877 922,880 932,880 946,877 953,873 968,872 972,875 983,874 986,878 987,899 986,914 983,917
972,917 968,920 953,919 946,915 932,912 922,912 919,915 917,944
920,950 920,963 917,976 908,986 905,995 906,1002 909,1008 919,1018 920,1027 919,1032
915,1037 915,1043 912,1053 912,1063 918,1066 944,1066
950,1064 963,1064 976,1067 986,1076 995,1079 1002,1078 1008,1075 1018,1065 1027,1064 1037,1068
1044,1070 1059,1072 1063,1071 1067,1063 1075,1061 1091,1061 1098,1064 1119,1061 1121,1069 1112,1098 1115,1119 1108,1121
1089,1115 1076,1117 1063,1109 1059,1111 1053,1120 1049,1139 1051,1149 1051,1161 1044,1175 1046,1181 1052,1187 1056,1193
1100,1187 1110,1194 1115,1203 1115,1231 1106,1238 1097,1242 1078,1244 1068,1238 1062,1232 1050,1234 1040,1232 1035,1242
1023,1242""")
W2 = P("""1023,1254 1040,1254 1047,1261 1053,1263 1065,1260 1068,1254 1094,1253 1104,1264 1117,1268 1123,1266 1131,1254
1142,1252 1165,1255 1184,1251 1195,1241 1187,1228 1189,1214 1185,1200 1186,1193 1190,1189 1203,1187 1210,1189 1224,1188
1227,1184 1222,1179 1212,1179 1206,1176 1187,1179 1183,1171 1189,1154 1190,1129 1193,1123 1191,1117 1181,1110 1174,1108
1161,1115 1150,1115 1130,1119 1125,1114 1123,1101 1126,1085 1131,1079 1133,1069 1129,1058 1131,1046 1125,1027 1127,1004
1139,1003 1144,1000 1156,1000 1165,1005 1172,1006 1184,1008 1191,1008 1193,1004 1195,975
1192,970 1192,957 1195,944 1204,934 1207,925 1206,918 1203,912 1193,902 1192,888
1197,883 1197,876 1200,867 1200,858 1196,855 1169,854
1162,856 1149,856 1146,855 1136,845 1130,842 1123,841 1114,844 1104,853 1091,856 1078,856
1071,853 1064,853 1062,845 1061,819 1063,811 1072,807 1072,800 1069,787 1069,781 1066,777 1064,771 1064,762 1067,755
1066,726 1063,721 1053,720 1044,723 1037,723 1032,727 1027,728 1018,727 1008,717 1002,714 995,713 986,716 976,725 963,728 954,727
947,723 940,723 925,720 921,721 917,728 915,730 893,731 883,729 857,736 853,742 861,756 858,777 849,794 831,794""")
W3 = P("""831,806 855,810 859,814 859,836 852,845 849,854 852,861 852,874 855,883 853,899 861,912 860,920 858,923 845,926
838,923 822,920 801,923 799,916 805,893 804,888 800,885 796,887 795,898 789,905 788,918 791,926 788,934 794,954 794,962""")
HA = P("""997,886 997,876 1008,870 1008,861 1005,852 1005,846 1001,840 1000,829 1003,821 1010,818 1014,811 1030,808 1034,808
1041,811 1048,811 1050,819 1051,845 1049,853 1040,857 1040,864 1043,877 1043,883 1048,889 1048,902 1045,908 1045,915 1047,938
1049,943 1053,944 1062,943 1068,941 1075,941 1080,937 1092,936 1102,940 1105,946 1110,951 1112,958 1112,965 1107,974
1107,980 1104,987 1104,995 1105,999 1112,1003 1115,1006 1114,1024 1119,1040 1119,1046 1116,1050 1101,1053 1088,1050 1075,1050
1067,1048 1067,1040 1064,1030 1064,1021 1069,1011 1069,1005 1072,995 1072,985 1067,982 1041,981 1034,984 1021,984 1018,981
1013,981 1010,974 1003,970 1000,963 1001,952 1005,946 1005,940 1008,931 1008,922 999,916""")
HB = P("""1062,1158 1059,1137 1062,1126 1065,1123 1075,1126 1089,1125 1097,1131 1107,1133 1118,1129 1130,1131 1148,1125
1159,1126 1168,1122 1176,1123 1181,1139 1179,1154 1171,1171 1175,1182 1173,1194 1179,1213 1178,1229 1181,1241 1165,1245
1158,1243 1132,1242 1125,1218 1124,1202 1132,1196 1134,1190 1134,1172 1132,1166 1123,1162 1108,1166 1105,1168 1103,1175
1095,1179 1075,1181 1061,1178 1057,1171""")
POOL = P("""935,756 945,754 950,743 965,743 979,755 986,758 995,758 1002,755 1010,747 1019,743 1035,743 1039,754 1049,757
1049,779 1038,783 1036,793 1014,793 1003,790 999,785 990,781 984,786 982,791 973,800 974,810 984,821 986,828 985,843 975,847
971,857 949,857 945,847 935,844 935,827 947,813 950,804 950,794 947,788 938,781 935,772""")

# ledges of the north pool; the others are this one turned or mirrored. The ends at '|' are at a bridge.
LEDGES = {   # name: (points, stub?)
 'nw':  "927,749 928,749 940,741 940,733",
 'n1':  "947,733 957,736 984,736 992,731 1001,729",
 'n2':  "1003,739 1014,738 1037,733",
 'ne':  "1044,733 1044,740 1056,749 1058,749",
 'e':   "1058,758 1056,762 1056,771 1060,781",
 'se':  "1060,787 1053,787 1048,792 1043,802",
 'in':  "1035,802 1030,800 1008,800 995,793 991,794 986,800 986,810 993,816 992,835 995,845",
 'so':  "995,851 989,851 984,856 978,866",
 's':   "970,866 966,864 957,864 947,867",
 'sw':  "940,867 940,859 933,854 927,851",
 'w1':  "927,843 927,822 929,810 923,800 921,790",
 'w2':  "931,790 929,784 930,778 928,771 928,760 927,758",
}
# bridges: inner edge (towards the pool), outer edge at the bridge, outer wall end points
BR = {
 'nw-n': ("940,733 947,733", "947,727 940,727", "947,723 940,723"),
 'n-ne': ("1037,733 1044,733", "1044,727 1037,727", "1044,723 1037,723"),
 'ne-e': ("1058,749 1058,758", "1064,758 1064,749", "1066,756 1067,751"),
 'e-se': ("1060,781 1060,787", "1066,787 1066,781", "1069,787 1069,781"),
 'se-in':("1043,802 1035,802", "1035,808 1043,808", "1034,808 1041,811"),
 'in-so':("995,845 995,851", "1001,851 1001,845", "1005,852 1005,846"),
 'so-s': ("978,866 970,866", "970,872 978,872", "971,875 979,874"),
 's-sw': ("947,867 940,867", "940,873 947,873", "940,878 947,876"),
 'sw-w': ("927,851 927,843", "920,843 920,851", "919,844 917,849"),
 'w-nw': ("927,758 927,749", "920,749 920,758", "917,751 920,758"),
}
def cutup(poly, ledges):
    from shapely.ops import polygonize
    from shapely.geometry import GeometryCollection
    net = unary_union([poly.boundary, MultiLineString(ledges)])
    return GeometryCollection([q for q in polygonize(net) if poly.buffer(0.01).contains(q.representative_point())])
def bridge(name, a, b, ledges):
    """The way over the gully, from the ledge right to the wall: these two lines are its edges (F001)."""
    ends = [0 if part in ('nw', 'ne', 'se', 'so', 'sw') else 3 for part in name.split('-')]  # 3 px on to the terrace
    s = lambda v: (v > 0) - (v < 0)
    (x0, y0), (x1, y1) = a
    ux, uy = s(x1 - x0), s(y1 - y0)
    x0, y0, x1, y1 = x0 - ux * ends[0], y0 - uy * ends[0], x1 + ux * ends[1], y1 + uy * ends[1]
    ox, oy = s(b[1][0] - a[0][0]) * abs(uy), s(b[1][1] - a[0][1]) * abs(ux)  # towards the wall
    strip = Polygon([(x0 - 6 * ox, y0 - 6 * oy), (x1 - 6 * ox, y1 - 6 * oy), (x1 + 16 * ox, y1 + 16 * oy), (x0 + 16 * ox, y0 + 16 * oy)])
    inside = strip.intersection(Polygon(ext, [HA, HB]))
    mid = Point(sum(p[0] for p in a + b) / 4, sum(p[1] for p in a + b) / 4)
    piece = [p for p in cutup(inside, ledges).geoms] if inside.geom_type == 'Polygon' else \
            [q for p in inside.geoms for q in cutup(p, ledges).geoms]
    piece = min(piece, key=lambda p: p.distance(mid))
    pts = []
    for x, y in piece.exterior.coords[:-1]:
        p = (round(x), round(y))
        if p not in pts:
            pts.append(p)
    return pts
rot = lambda p: (1920 - p[1], p[0] - 64)
mir = lambda p: (p[0], 1792 - p[1])
idt = lambda p: p
EAST = {  # its east side runs the other way: the ramp lies at (1186, 918)
 'n1': "1187,883 1185,887 1182,906 1183,912 1181,919",
 'n2': "1191,917 1189,928 1183,939 1185,950 1185,968 1187,973",
}
SOUTH = {
 'nw': "925,1043 931,1043 940,1055 941,1059",
 'n1': "951,1059 953,1057 970,1056 984,1056 992,1061 1001,1063",
 'n2': "1003,1055 1014,1054 1035,1057 1037,1060 1037,1068",
 'ne': "1044,1070 1044,1051 1056,1043 1058,1043",
 'in': "1035,990 1030,992 1008,992 995,999 991,998 986,992 986,982 993,976 992,957 994,946 1005,946",
 'so': "1005,940 989,940 984,936 978,926",
 'w2': "931,1002 929,1008 930,1014 928,1021 927,1034 925,1036",
}
SOUTH_BR = {
 'nw-n': ("941,1059 951,1059", "951,1064 941,1064", "950,1064 944,1066"),
 'w-nw': ("925,1036 925,1043", "919,1043 919,1036", "915,1043 916,1036"),
}
SOUTH_NONE = {'n-ne', 'in-so'}

out = {k: [] for k in ('training-grounds', 'north-pool', 'east-pool', 'south-pool', 'passages')}
n = {'wall': 0, 'ledge': 0, 'floor': 0}
def new(kind):
    n[kind] += 1
    return '%s-%d' % (kind, n[kind])
def add(g, id_, layer, cls, dd, extra=''):
    out[g].append('<path id="%s" data-layer="%s" class="%s"%s d="%s"/>' % (id_, layer, cls, extra, dd))

pools = [POOL, [rot(p) for p in POOL], [mir(p) for p in POOL]]
ext = W1 + W2 + W3
floor = ' '.join([d(ext, 1), d(HA, 1), d(HB, 1)] + [d(p, 1) for p in pools])
add('training-grounds', 'floor-1', 'floor-L0', 'rm-f-floor_field', floor, ' fill-rule="evenodd"')
n['floor'] = 1
for i, w, c in (('wall-t696b9x', W1, 0), ('wall-t3d073', W2, 0), ('wall-t92de9', W3, 0), ('wall-t20a86', HA, 1), ('wall-tebd2a', HB, 1)):
    add('training-grounds', 'wall-t57e6f' if i.endswith('x') else i, 'walls', 'rm-s-wall', d(w, c))
# two low steps in the tunnels
add('training-grounds', new('ledge'), 'walls', 'rm-s-wall', 'M852,787 L858,790 L866,792')
add('training-grounds', new('ledge'), 'walls', 'rm-s-wall', 'M1106,1238 L1111,1242 L1113,1250')

# one line past the bridges: the inner edge of a bridge is part of the ledge
RUNS = [['n2','ne','e','se','in','so','s','sw','w1'], ['w2','nw','n1']]
SRUNS = [['n2'], ['ne','e','se','in'], ['so','s','sw','w1'], ['w2','nw','n1']]
RID = {'north-pool': ['tcf887','t696b9'], 'east-pool': ['tb184f','tbf5c1'], 'south-pool': ['t5a1ab','t4a254','t28b80','tb968e']}
for g, f in (('north-pool', idt), ('east-pool', rot), ('south-pool', mir)):
    south = g == 'south-pool'
    ledges = []
    for rid, run in zip(RID[g], SRUNS if south else RUNS):
        pts = []
        for name in run:
            own = {'south-pool': SOUTH, 'east-pool': EAST}.get(g, {})
            q = P(own[name]) if name in own else [f(p) for p in P(LEDGES[name])]
            pts += [p for p in q if not pts or p != pts[-1]]
        ledges.append(pts)
        add(g, 'ledge-' + rid, 'walls', 'rm-s-wall', d(pts))
    for name, (a, b, r) in BR.items():
        if south and name in SOUTH_NONE:
            continue
        a, b = [f(p) for p in P(a)], [f(p) for p in P(b)]
        if south and name in SOUTH_BR:
            a, b = P(SOUTH_BR[name][0]), P(SOUTH_BR[name][1])
        piece = bridge(name, a, b, ledges)
        add(g, new('floor'), 'floor-L1', 'rm-f-floor_built', d(piece, 1))
        # the two sides of the gully run on under it, from the ledge to the wall (F003)
        sg = lambda v: (v > 0) - (v < 0)
        ox, oy = (0, sg(b[0][1] - a[0][1])) if a[0][1] == a[1][1] else (sg(b[0][0] - a[0][0]), 0)
        (p, q), parts = a, name.split('-')
        ix, iy = sg(q[0] - p[0]), sg(q[1] - p[1])
        c0, c1 = [int(k in ('nw', 'ne', 'se', 'so', 'sw')) for k in parts]  # 1 px in at the corner, to lie wholly on the bridge
        for x, y in ((p[0] + ix * c0, p[1] + iy * c0), (q[0] - ix * c1, q[1] - iy * c1)):
            cut = LineString([(x, y), (x + 20 * ox, y + 20 * oy)]).intersection(Polygon(piece).buffer(0.01))
            cut = max(getattr(cut, 'geoms', [cut]), key=lambda c: c.length)
            add(g, new('wall'), 'walls-hidden', 'rm-s-wall', d([(round(u), round(v)) for u, v in (cut.coords[0], cut.coords[-1])]))

for s in ("1023,1242 1023,1254 985,1254 985,1242", "794,962 806,962 806,1000 794,1000", "831,794 831,806 793,806 793,794"):
    add('passages', new('floor'), 'context', 'rm-f-floor_field', d(P(s), 1), ' data-covered="yes"')

svg = open('out/drawing.svg').read()
head = re.match(r'.*?</defs>\n?', svg, re.S).group(0)
names = {'training-grounds': 'Training Grounds', 'north-pool': 'North Pool', 'east-pool': 'East Pool', 'south-pool': 'South Pool', 'passages': 'Passages'}
body = ''.join('<g id="%s" data-name="%s">\n%s\n</g>\n' % (g, names[g], '\n'.join(v)) for g, v in out.items())
open('out/drawing.svg', 'w').write(head + body + '</svg>\n')
