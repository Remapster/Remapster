"""Writes the decor into out/decor.svg: each area group is filled afresh."""
import json, re

roads = json.load(open('scratch/roads.json'))
A = {k: [] for k in ('gorge', 'west-lowland', 'east-highland', 'zegham-hill', 'exits')}

def fill(area, id, layer, cls, d):
    A[area].append(f'<path id="{id}" data-layer="{layer}" class="{cls}" d="{d}"/>')

# water: the shore lines are the cartographer's; the wash runs up to them and on under the bridges
fill('gorge', 'water.zeikt-gorge', 'water', 'rm-f-water',
     'M412,1040 L428,1033 L438,1027 L443,1031 L471,1029 L477,1032 L490,1029 L500,1019 L516,1014 L540,999 L550,998 L567,1002 L574,1000 '
     'L586,997 L596,987 L612,982 L637,967 L649,966 L662,970 L675,968 L681,965 L691,967 L697,965 L717,968 L730,967 L746,965 '
     'L756,955 L772,950 L796,935 L813,931 L822,938 L823,951 L814,958 L803,954 L791,955 L780,965 L764,970 L739,985 L727,986 '
     'L713,987 L708,984 L697,986 L682,982 L663,987 L637,986 L630,987 L620,997 L604,1002 L578,1017 L570,1020 L541,1018 '
     'L535,1019 L524,1029 L508,1034 L483,1049 L473,1050 L458,1046 L453,1049 L443,1049 L438,1052 L437,1055 L428,1049 L412,1046 Z')
fill('east-highland', 'water.zeikt-upper', 'water', 'rm-f-water',
     'M822,938 L836,940 L848,936 L877,941 L902,940 L909,943 L918,938 L927,940 L936,936 L940,929 L941,920 L951,908 L974,903 '
     'L990,906 L998,904 L1003,898 L1004,889 L1012,879 L1020,876 L1030,876 L1037,879 L1046,874 L1062,876 L1069,879 L1069,882 '
     'L1050,885 L1043,889 L1028,885 L1016,888 L1013,903 L1002,914 L986,916 L973,914 L957,917 L950,924 L948,935 L940,945 '
     'L924,948 L912,953 L900,949 L880,953 L870,949 L851,945 L842,950 L823,951 Z')
fill('east-highland', 'water.obere', 'water', 'rm-f-water',
     'M1225,1041 L1238,1040 L1240,1061 L1242,1073 L1239,1086 L1237,1104 L1240,1125 L1244,1129 L1256,1130 L1266,1134 L1272,1144 '
     'L1272,1156 L1270,1168 L1272,1189 L1271,1191 L1258,1193 L1256,1191 L1257,1181 L1254,1168 L1257,1156 L1257,1149 '
     'L1253,1144 L1244,1143 L1231,1138 L1224,1127 L1222,1104 L1225,1091 L1227,1072 L1224,1052 Z')

for name, (area, d) in roads.items():
    fill(area, name, 'decorations', 'rm-f-road', d)

def planks(area, id, segs):
    d = ' '.join(f'M{a},{b} L{c},{e}' for a, b, c, e in segs)
    A[area].append(f'<path id="{id}" data-layer="decorations" class="rm-s-decoration" d="{d}"/>')

planks('gorge', 'planks.timber-bridge', [(717, 967, 725, 967), (717, 972, 725, 972), (718, 977, 726, 977), (718, 982, 726, 982)])
planks('gorge', 'planks.low-bridge', [(568, 1005, 574, 1005), (569, 1010, 575, 1010), (570, 1015, 576, 1015)])
planks('east-highland', 'planks.creek-bridge-west', [(973, 906, 980, 906), (973, 911, 980, 911)])
planks('east-highland', 'planks.creek-bridge-east', [(1227, 1101, 1227, 1107), (1232, 1101, 1232, 1107)])
planks('east-highland', 'planks.creek-bridge-south', [(1259, 1165, 1259, 1171), (1264, 1165, 1264, 1171)])

# landmarks
A['gorge'].append('<use id="drachenfall" data-layer="landmarks" href="#rm-waterfall" x="798" y="919" width="24" height="40"/>')
A['west-lowland'].append('<polygon id="outpost.hut" data-layer="landmarks" class="rm-f-paper" points="525,1275 516,1267 510,1274 519,1282"/>')
s = open('out/decor.svg').read()
for k, els in A.items():
    body = '\n'.join(els)
    s = re.sub(rf'(<g id="{k}"[^>]*>).*?(</g>)', lambda m: m[1] + '\n' + (body + '\n' if body else '') + m[2], s, flags=re.S)
open('out/decor.svg', 'w').write(s)
