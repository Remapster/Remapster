import json
p='out/handoff.json'; h={e['id']:e for e in json.load(open(p))}
h['hall-pillars']['text']="The six small closed outlines in the great hall are rock drawn on purpose, no holes or pits: four pillars at (976,1010), (960,1056), (1003,1055), (1036,1030) and two lower rocks at (944,1018), (958,1098), about 3 yalm high. The floor is now left out inside them, so the paper shows there. The game's map leaves them out, but people have to walk round them. The rounded bumps of the hall wall beside the west arch, at (1034,980) and at (1002,1096) are pillars that stand against the wall. The thin fire stands are not drawn."
h['statue-platform']['text']="A rock platform with a statue lies just inside the middle west arch, the way in. It rises gently from the arch to 2 yalm over the hall. People can walk down its sides (about 30 to 35 degrees); its front is steeper, 2 yalm down over about 2 yalm. It has no line, because one would look like a wall across the entrance. A landmark for the statue at (930,1056) would explain the place."
h['statue-room']['text']="The small room at the end of the short way south of the hall holds a statue on a raised stone at (1056,1123). No line is drawn for it; it wants a landmark."
h['ways-on']['text']="Three corridors lead on to other maps of the castle and are not zone exits: west at (896,864) to 151/6, east at (1280,992) to 151/2 and south-east at (1152,1312) to 151/5. Each now runs 32 px past the edge of this map's data in context, and compose fades it."
h['ways-on']['applies_to']={"box":[860,840,1316,1330]}
e=h.pop('entrance-bend'); e['id']='entrance-way'
e['text']="West of the zone line at x 765 the way beyond the exit is drawn straight to x 690 and fades there, as on the game's map. The geometry bends south after that; the bend is left out on purpose, and it lay where the exit's arrow goes. The way is marked as not covered, so that its walls are solid like those of the other corridors and as on the game's map."
h['entrance-way']=e
def add(i,f,box,t): h[i]={"id":i,"for":f,"applies_to":{"box":box},"text":t}
both=["decorator","reviewer"]
add('east-stairs',["decorator"],[1218,984,1274,1000],"One flight of stairs fills the east corridor from x 1220 to 1272, wall to wall, and climbs east from -0.2 to 7.8 yalm. The floor there is plain, for the decorator to draw the stairs on.")
add('octagon-rooms',both,[1036,972,1216,1204],"The three small rooms at (1184,992), (1120,1184) and (1056,1120) are drawn as straight-sided octagons on purpose: square stone rooms with rock columns across the corners. The game's map draws them round.")
add('narrow-door',both,[1174,1036,1196,1050],"The wall is drawn in by 2 px on both sides at (1184,1043): the door there is 8 px wide, narrower than the corridor. The trap door just south of it is plain floor (R-07), no hole.")
add('two-grounds',both,[908,970,1076,1140],"The great hall is natural ground, earth with grass between rock walls. The corridors and small rooms are laid floor, because their walls are of set stones. The change of colour at the hall's arches is meant.")
json.dump(list(h.values()),open(p,'w'),indent=1)
open('out/report.md','w').write('''# Castle Oztroja, map 151/1, round r0

There were no remarks and no open findings for this role. The ticket asks for the style guide of today; this is what changed.

- **Floors** (F-01): the great hall is natural ground now, with earth, grass and rock walls. Corridors and small rooms stay laid floor. The two meet at the hall's arches.
- **Walls** (W-01, W-02): the three small rooms are straight-sided octagons with built walls, from the data: square rooms with columns across the corners. They were uneven rings before. The hall's rock wall and the straight corridors are as they were.
- **Passages** (E-03): the ways to 151/6, 151/2 and 151/5 run on 32 px past the data's edge and fade. They stopped with a hard edge before.
- **Exit** (E-02): the way beyond the zone line goes straight to x 690, about as far as on the game map. Its bend south is left out.
- **Exit walls**: marked as not covered, so they are solid as on the game map. compose had dashed them.
- **Door** (R-06): the door at (1184, 1042) has its true width of 8 px; the corridor behind it is 12 px wide.
- **Holes and pits** (W-11, W-12): none on this map. The six closed outlines in the hall are solid rock, so they have no mark, and the floor is left out inside them. The trap door at (1184, 1046) is plain floor (R-07).
- **Styles**: the drawing's own copy of the wall width and the natural floor colour is that of today's tokens.

The checks: lint and reach are clean. `doors` still lists five small boxes with no wall line at them: the trap door and four boxes of about 1 px beside the two real doors. Both real doors are open. `drops` still lists 13 drops with no line near. They lie at the thin fire stands and at the rock banks and pillars along the hall's wall, whose line runs between foot and top.

Unsure of:
- the statue platform's front edge, 2 yalm down over about 2 yalm. It is at the limit of what people can walk up. It has no line, as its sides can be walked and a line would look like a wall across the way in;
- the solid walls at the exit: compose's own judgement was "covered";
- the corridors' floor: the pictures show bare brown ground with no paving. Their walls of set stones decided for laid floor;
- the ways to 151/6 and 151/5: they open into the gardens of those maps soon after the edge, so the last part of the 32 px may be longer than the real corridor.
''')
