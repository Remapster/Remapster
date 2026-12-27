import json,re
def V(xs,y0,y1): return ' '.join(f'M{x},{y0} L{x},{y1}' for x in xs)
def H(ys,x0,x1): return ' '.join(f'M{x0},{y} L{x1},{y}' for y in ys)
S=[]
def s(i,d): S.append(f'<path id="stairs-{i}" data-layer="stairs" class="rm-s-stair" d="{d}"/>')
# halls: 28 to 32 yalm
s('hall-north',V([890,895,961,966],794,806)+' '+H([833,838],922,934))
s('hall-south',V([890,895,961,966],1178,1190)+' '+H([1146,1151],922,934))
s('hall-west',H([954,959,1025,1030],730,742)+' '+V([769,774],986,998))
s('hall-east',H([954,959,1025,1030],1114,1126)+' '+V([1082,1087],986,998))
# up to the broken walls, 32 to 34
s('broken-north',H([896,901],922,934)); s('broken-south',H([1083,1088],922,934))
s('broken-west',V([833,838],986,998)); s('broken-east',V([1018,1023],986,998))
# down to the centre chamber, 32 to 31
s('centre',H([963,968,1016,1021],922,934)+' '+V([900,905,951,956],986,998))
# the climbs in the east
s('climb-north',V(range(1219,1242,5),922,934)+' '+H(range(933,958,5),1242,1254))
s('climb-south',V(range(1219,1242,5),1050,1062)+' '+H(range(1026,1052,5),1242,1254))
s('climb-hall',H(range(1029,1080,5),1306,1318))
s('climb-exit',H(range(1157,1208,5),1306,1318))
E1=f'<path id="stairs-ledge" data-layer="stairs" class="rm-s-stair" d="{V([1281,1286],1114,1126)} {V([1291],1116,1124)}"/>'
A='<use id="drop-ledge" data-layer="decorations" href="#rm-one-way" x="1279" y="1110.5" width="50" height="18"/>'
t=open('decor.svg').read()
t=t.replace('data-name="Necropolis halls">\n','data-name="Necropolis halls">\n'+'\n'.join(S)+'\n').replace('data-name="East hall">\n','data-name="East hall">\n'+E1+'\n'+A+'\n')
open('out/decor.svg','w').write(t)
L=json.load(open('out/labels.json')); l=L['labels'][0]
l['arrow'].update(gap=34,length=80)
l['label'].update(align='left',valign='middle',offset=[42,91])
l['note']='exits: Batallia Downs; gamemap: printed at (1534, 1310)'
json.dump(L,open('out/labels.json','w'),indent=1)
json.dump([
{"id":"bone-beds-left-out","for":["reviewer"],"text":"The shallow stone-rimmed beds of bones, nine in each large hall and one in the centre chamber, are left out on purpose: the game map draws none, they are floor, and 37 small squares would crowd the halls. The slabs and coffins are left out for the same reason.","applies_to":{"box":[688,752,1168,1232]}},
{"id":"small-one-way","for":["reviewer"],"text":"The red arrow over the 52 yalm ledge is drawn at under half its usual size (50 px long). At its own size its head would lie past the east wall of the hall, which is only 32 px from the ledge (E-09 against L-06).","applies_to":{"box":[1279,1108,1331,1130]}},
{"id":"short-flights","for":["reviewer"],"text":"The flights of 5 to 7 px at the large halls, near the broken walls and round the centre chamber have two lines each, as lines stand 4 to 6 px apart. The texture shows steps on all of them.","applies_to":{"box":[688,752,1168,1232]}}],open('out/handoff.json','w'),indent=1)
json.dump([],open('out/replies.json','w'))
