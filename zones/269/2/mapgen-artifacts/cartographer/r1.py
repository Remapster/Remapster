import re,json
s=open('scratch/draw.py').read()
# rims on the hall side; the floor follows them, the lobes are pit only
s=s.replace('def d(s,z=False):','''RN="1238,771 1238,776 1232,784 1234,796 1245,796 1254,791 1261,792 1261,780 1260,773"
RE="1310,823 1304,822 1296,816 1289,816 1284,819 1284,829 1289,838 1288,845 1302,844 1306,843"
P="1238,966 1238,960 1243,957 1251,958 1254,966 1251,973 1248,976 1243,974"
def d(s,z=False):''',1)
s=s.replace('S(B,C1,E,C2,N,C3)','S(B,C1)+S(RE)[::-1]+S(C2)+S(RN)[::-1]+S(C3)')
s=s.replace('{d(K,1)}"/>\']','{d(K,1)} {d(P,1)}"/>\']')
s=s.replace('("wall-t931ca",d(E)),("wall-tfdfd6",d(N))','("wall-t931ca",d(" ".join(S(E)+S(RE)[1:-1]),1)),("wall-tfdfd6",d(" ".join(S(N)+S(RN)[1:-1]),1)),("wall-t900d2",d(P,1))')
s=s.replace('''    g.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls" d="{p}"/>')''','''    pit=' data-pit="1"' if i in("wall-t931ca","wall-tfdfd6","wall-t900d2") else ''
    g.append(f'<path id="{i}" class="rm-s-wall" data-layer="walls"{pit} d="{p}"/>')''')
s=s[:s.index('json.dump([')]
open('scratch/draw_r1.py','w').write(s)
h=[e for e in json.load(open('out/handoff.json')) if not e['id'].startswith('lava')]
h.insert(0,{"id":"lava-pools","for":["decorator","reviewer"],"text":"The three lava pools are drawn as pits (W-12), as on 269/1: wall-tfdfd6 north, wall-t931ca east, wall-t900d2 south. compose fills them, so no lava shape or edge goes over them. The north and east ones run on behind the line of the cave wall, as on the game map. The walkable data does have floor in all three, at about -60.5; they are pits to match the other map and the game map.","applies_to":{"box":[1228,742,1338,980]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
