import re,json
p='out/drawing.svg'; s=open(p).read()
def setd(i,old,new):
    global s
    a='id="%s" class="rm-s-wall_built" data-layer="walls" d="'%i
    assert s.count(a+old+'"')==1,i
    s=s.replace(a+old+'"',a+new+'"')
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
setd('wall-ta59f2','M890,1061 V1082 H838 V1030 H859','M869,1030 H890 V1082 H838 V1030 H859'); drop('wall-7')
setd('wall-t4307d','M1189,1030 H1210 V1082 H1158 V1061','M1158,1051 V1030 H1210 V1082 H1158 V1061'); drop('wall-t139bf')
setd('wall-t2fb46','M997,1158 H1018 V1179','M1018,1189 V1210 H966 V1158 H1018 V1179'); drop('wall-6')
open(p,'w').write(s)
p='out/handoff.json'; h=json.load(open(p))
e=[x for x in h if x['id']=='lift-rooms'][0]
old=" Each has two doorways. By E-10 each is a plain platform with the label Elevator; the last run named them Lift."
assert old in e['text']
e['text']=e['text'].replace(old," The north one has two doorways, the other three have one each (elevator-rooms-one-door). By E-10 each is a plain platform with the label Elevator.")
i=h.index(e)
h.insert(i+1,{"id":"lift-rooms-closed-doorways","for":["decorator","reviewer"],"applies_to":{"box":[830,960,1218,1214]},
"text":"Three doorways of the lift rooms are closed by the room's wall on purpose (elevator-rooms-one-door): (890,1056) of the west one, (1184,1030) of the east one, (992,1158) of the south one. In 3D each is walled up, seen from both sides. The short neck in front of each stays as floor and is a dead end. The game map draws these ways open. The doors of the brief at (864,1030), (1158,1056) and (1018,1184) are the ways in."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Pso'Xja 9/4, cartographer, round r0 (regeneration)

One remark to carry out, elevator-rooms-one-door. No open findings.

## elevator-rooms-one-door: done

Three doorways are closed with the wall line of the room, straight across the gap:

- (890, 1056), east side of the west elevator room: wall-ta59f2 now runs through; wall-7 is joined into it.
- (1184, 1030), north side of the east one: wall-t4307d now runs through; wall-t139bf is joined into it.
- (992, 1158), north side of the south one: wall-t2fb46 now runs through; wall-6 is joined into it.

The short neck in front of each stays as floor. Still open, 10 px wide: (864, 1030), (1158, 1056), (1018, 1184), and both doorways of the north elevator room, (1030, 864) and (1056, 890).

I looked at the three in 3D from the neck and from inside the room: each is walled up on both sides. The west room's other doorway, (864, 1030), seen from its neck, has a door leaf.

## Left as it was

Everything else, the round hall with its pit too. The handoff on the lift rooms is brought up to date, and a new entry names the three closed doorways, as the game map draws those ways open.

## Checks

CHECKS

## Unsure

- Pit or hole, as in the last run: the data has floor at the foot of the round hall's shaft, but no doorway was seen there, and a floor nobody sees at -16.8 yalms seems to stop a fall. If players can drop in and walk there, change `data-pit` to `data-hole` on wall-te09d0.
""")
