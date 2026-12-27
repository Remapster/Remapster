import json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
r('L1066,1077"','L1066,1077 L1069,1080 L1071,1084"')
r('M1050,1095 ','M1041,1101 L1044,1099 L1047,1096 L1050,1095 ')
r('M1037,1112 ','M1029,1112 L1037,1112 ')
r('L1034,1136"','L1034,1136 L1038,1137 L1041,1139 L1043,1143"')
i=s.index('<path id="wall-ta40eb"')
s=s[:i]+'''<path id="ledge-ta100d.1" class="rm-s-wall" data-layer="walls" d="M786,1173 L781,1175 L781,1182 L779,1189"/>
<path id="ledge-ta100d.2" class="rm-s-wall" data-layer="walls" d="M785,1202 L792,1203 L798,1201 L806,1203 L815,1200"/>
'''+s[i:]
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='tunnel-ledges':
        e['text']="Four ledges the game map does not show: drops of about 1.1 to 2 yalm on the way down to the south cavern. They cross the way from wall to wall on purpose, because the steps do; this replaces the earlier note that each has a way round. Only beside the east wall at the foot of ledge-1, near (1072, 1084), and at the west end of ledge-3, near (1024, 1112), is the ground a steep slope and not a step. People get down over them; whether they can get back up is not known from the data. They are no stairs."
    if e['id']=='southwest-tunnel':
        e['text']="The tunnel to 176/4 is not on the game map, which closes the cavern in the west. It is in the data and drawn on purpose. The shelf in its bend, 1.4 to 2.2 yalm over the way, has two ledges, open between them at about (781, 1196) where the ground slopes. The narrower banks along the water have no line."
json.dump(h,open(p,'w'),indent=1)
