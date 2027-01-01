import json
p='out/decor.svg'; s=open(p).read()
ponds=[('water.pond-west','M947,1034 L941,1036 L932,1035 L928,1038 L926,1043 L926,1049 L935,1052 L939,1050 L944,1047 L950,1045 Z'),
('water.pond-middle','M1060,1056 L1062,1062 L1062,1068 L1066,1072 L1066,1077 L1072,1077 L1075,1076 L1077,1070 L1077,1062 L1074,1057 L1069,1054 L1063,1053 Z'),
('water.pond-east','M1119,1000 L1121,1004 L1126,1006 L1131,1008 L1134,1009 L1137,1006 L1135,1002 L1132,998 L1127,996 L1124,997 Z')]
new=''.join(f'<path id="{i}" data-layer="water" class="rm-f-pond" d="{d}"/>\n' for i,d in ponds)
m='<path id="stair-hall-1"'
assert s.count(m)==1 and 'pond-west' not in s
open(p,'w').write(s.replace(m,new+m))
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='dips-no-water':
        e['id']='dip-ponds-filled'
        e['text']="By ticket-2026-12-31 and W-12 the three dips near (936, 1043), (1069, 1064) and (1128, 1003) are ponds in the pond colour (rm-f-pond), from shore to shore and from wall to wall. The brief's table Hollows with water lists deep water at all three. People walk through them, so only the cartographer's light shores cross the way and no wall does. The 3D view and the game map show no water there; that is known. The data's water runs on into side holes at (921, 1054) and (1141, 1017); these are not drawn, so they have no fill."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
