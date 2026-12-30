import json
f='out/drawing.svg'; s=open(f).read()
for dx,dy in [(0,0),(512,160),(192,384),(-256,544)]:
    a='L%d %d L%d %d"'%(680+dx,790+dy,684+dx,790+dy); assert s.count(a)==1
    s=s.replace(a,'L%d %d"'%(681+dx,791+dy))
a='L1079 588 L1073 583 L1073 575 L1077 568 L1073 564 L1077 561 Z'; assert s.count(a)==1
s=s.replace(a,'L1080 588 L1075 583 L1075 576 L1076 570 L1072 566 L1077 561 Z')
open(f,'w').write(s)
h=json.load(open('out/handoff.json')); H={e['id']:e for e in h}
H['cliffs-from-heights']['text']="The cliff lines follow the height data, about half way up each cliff, and not the traced lines. At D-10 (519-561, 1258-1364), E-12 (565-625, 1451-1518) and F-9 (751-810, 1158-1200) they used to cut across sand people can walk on; since 2026-12-30 they follow the cliff in the texture there, up to about 23 px farther out."
H['doors-as-blocks']['text']=H['doors-as-blocks']['text'].replace('Only _3h0 is a real door.','Only _3h0 is a real door. The wall lines across the covered ways are drops, see mouth-drops.')
DR=['decorator','reviewer']
def box(*b): return {'box':list(b)}
h+= [
 {'id':'mouth-drops','for':DR,'meant':True,'applies_to':box(455,775,1275,1500),'text':"Eight covered ways open about 2.8 yalm up in a trench wall, so people drop from them into the trench and cannot climb back. A ledge (ledge-5 to ledge-12) crosses each mouth; without a red one-way arrow the way would look shut. Each needs one (E-09), pointing into the trench: z3hu (717, 821) north; z3hs (790, 784) west; z3hg (981, 1198) west; z3hi (880, 1130) south; z3hk (1269, 911) west; z3hq (459, 1263) east; z3ho (491, 1360) east; z3hc (528, 1493) north. For all but z3ho the data finds no way back up; at z3ho the drop is as tall, but the data says there is a way back. If people only arrive by these exits, E-09 wants no brown exit arrow there: please weigh that against F004, which asked for an arrow or leader on each way."},
 {'id':'trench-lips','for':DR,'applies_to':box(420,776,1196,1335),'text':"The short bent lines before four trench ends (ledge-1 to ledge-4, near (677, 784), (1189, 944), (869, 1168) and (421, 1328)) are the outer edge of a raised stone slab. By the data people can drop from it to the sand, about 1.7 yalm to the south-west, and not get up there. The trench ends themselves are sand ramps and stay open; the way in goes round the slab."},
 {'id':'caves-moved-aside','for':DR,'applies_to':box(1068,538,1690,1030),'text':"The exit caves are in the data now. At Kuftal Tunnel the way has its loop to the south, moved up to about 6 px north so that its dashes stay clear of the cliff. The caves to Korroloka Tunnel (about 10 px) and Rabao (about 6 px) are also drawn beside their true place, as they really run under the cliff line."},
 {'id':'labels-on-lines','for':['decorator'],'applies_to':box(400,520,1130,1400),'text':"In my preview the second line of some exit names lies on lines: 'Map #8' on the mouth to Kuftal Tunnel at (1085, 558), 'Map #5, #6' on the cliff at (435, 1385), and the name with 'Map #2' on Revelation Rock at (940, 950). I only draw walls and floors, so this is left to you (#92)."}]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
json.dump([{'id':'F007','reply':'fixed','text':"The edge of floor-1 now runs on the wall line by (1677, 969), (1681, 973) and (1682, 979) to (1679, 985). The preview shows no strip of paper there any more.",'changed':['floor-1']}],open('out/replies.json','w'),indent=1)
open('out/report.md','w').write("""# Western Altepa Desert, map 125/0, regeneration of 2026-12-30, round r0

There was no feedback for the cartographer. One finding was open:

- **F007:** fixed. At the mouth to Korroloka Tunnel the floor's edge now follows the cliff line.

## The whole desert (#283)

I compared the floor people can reach with the drawing. Nearly all of the desert was there already, with full lines. Three places were cut off by a cliff line that ran across the sand; it now follows the cliff in the texture:

- D-10, west side of the big hill
- E-12, south end of Scorchvale
- F-9, south-west corner of the bay

## Drops at the trenches

- **Mouths of covered ways.** Eight open about 2.8 yalm up in a trench wall. Each has a ledge across it now, and needs a red arrow from the decorator.
- **Stone slabs at four trench ends.** Their outer edge is a drop of about 1.7 yalm, so it has a short ledge. The trench ends stay open.

## Exit caves

They are in the data now. The way to Kuftal Tunnel has its loop to the south. The ways to Korroloka Tunnel and Rabao stay about 10 and 6 px beside their true place, because they really run under the cliff line.

## Left as it was

- The low desert outside the cliffs: five fading strips, as on the game map. The data gives no way to it.
- Revelation Rock, the high plateau, the ponds and the other ruin walls.
- Names and their second lines (#92) are the decorator's. My handoff names three that lie on lines in my preview.

## Unsure

- **Ledge or open mouth.** The style guide wants a line at every drop, but no line across the mouth of a covered way. I chose the line, since people cannot get back up. An editor may see it the other way.
- **Exits by these mouths.** If nobody can climb up to them, people only arrive there, and the brown exit arrows would be wrong. For z3ho the data says there is a way back up. I could not try it in the game.
- **Stone slabs.** That people get in round the slab is my reading of the heights and the 3D view.
- Still open from the last run: the hole in the trench wall at (1030, 1103), the blind cave at (752, 1510), whether the pit in the central court leads down to Quicksand Caves, and the south and west edge of the high plateau.

## Checks

`svgq finish` still lists loose ends, doors and drops. The loose ends are ledge strokes and fading ends, and the doors are pillars and blocks, apart from _3h0, which has its opening. I did not go through the list of about 3,500 drops one by one; I went through the lines in `stops.geojson` that have no drawn line near them.
""")
