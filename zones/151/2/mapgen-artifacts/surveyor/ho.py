import json
h=json.load(open('out/handoff.json'));d={x['id']:x for x in h}
ring=[226,242,271,287]
d['open-drop'].update({'for':['cartographer','decorator','reviewer'],'text':"The two large openings inside the ring are holes: open drops of about 16 yalm, from the ring at 15.7 to the floor of a hall at 0 that belongs to map 151/1. They are not solid rock and not missing floor. The ring's inner edge is a ledge, uneven, all the way round each; the game map draws both edges. The rules for holes and pits (W-11, W-12) hold, and E-09 says a hole has no red arrow. A rock tip at about (244, 252), top at 14.8, stands up from the hall in the north opening: it is not on this map."})
d['rock-pillars']['text']="The four round bumps on the ring, at about (229, 258), (229, 269), (251, 274) and (258, 245), are the feet of rock pillars that rise to the ceiling, cut open by the trim. They hide a little floor at their feet, which the cover counts as hidden. The level 1 pieces there (P8, P9, P11, P12, P13 in the brief) are the slopes of these feet, not a bridge or a storey. The game map does not draw them."
d['wall-across-south-hall'].update({'for':['cartographer','decorator','reviewer'],'text':"The line across the south hall at u 272 is the closed stone door _47n (seen in 3D from both sides: it fills the whole width until it opens). By R-07 a door that opens by a lever or key is an opening like any other, with no sign and no label unless the game map names it, and it names none. The brief gives the door 4 yalm. Behind it is the end of the same hall, with two braziers and a small stand at the east wall by doors _47q to _47t. The game map draws the hall without this wall."})
d['north-stairs']['text']="The long north corridor climbs by stairs (the dark bands), from 15.7 to 55.8, and its side walls have few wall lines in the preview. Both sides are walled all the way: take them from the floor's edge. The same holds for the ends of the west corridor, about (184-208, 280), which climbs to 31.8, and the east one, about (320-329, 248), which goes down to 7.8."
d['north-stairs']['for']=['cartographer','decorator']
d['open-ends'].update({'for':['cartographer','decorator','reviewer'],'text':"Four corridors go on at walking height in other maps of the zone, seen in 3D: (224, 216) west to 151/6, (320, 248) west to 151/1, (208, 280) east to 151/3 and (288, 296) east to 151/5. They are passages: leave them open. The brief lists no exits because these are not zone lines. The fifth passage in the brief, (248, 192) to 151/4, is not like them: see north-ledge."})
h.append({'id':'north-ledge','for':['cartographer','decorator','reviewer'],'applies_to':{'box':[246,190,250,197]},'text':"This corrects my earlier open-ends, which counted the north corridor as open; F001 was right. The floor data stops at v 192, but the floor runs on level at 55.8 to about v 195.5 and meets a stone face about 6 yalm high across the full width. Nobody can walk on south. On top of the face, at about 61.8, a corridor of 151/4 begins, open to this one, with no wall or railing on its edge. So the line there is a ledge with its high side south. By its shape it may be a one-way drop from 151/4 into this map (E-09); that people can jump down is not proven by the data. The game map only shows the corridor closed here."})
h.append({'id':'built-or-natural','for':['cartographer','reviewer'],'applies_to':{'box':ring},'text':"Corridors, wide halls and square chambers have straight walls of laid stone. The ring is the uneven place: its inner edge and its outer banks are rough and bent. Its ground has the same earth texture as the corridors, so the texture does not decide the floor's kind."})
h.append({'id':'chambers','for':['cartographer','reviewer'],'text':"The data has no rooms on this map: every chamber, also those behind the doors _473 and _471, belongs to the zone itself, so none is one the game keeps apart (R-02). The thin level 1 strips at 18.7 to 20 yalm along the chambers' sides are the sills of wall niches, not floor to draw."})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Castle Oztroja, map 151/2: survey notes

## Trims
One trim, `castle`, unchanged from the last run. All floor of this map is one piece on level 0 (7.8 to 56 yalm), and no walkway lies over other floor of this map.

One operation: cut everything more than 3 yalm over the floor. It takes off the ceilings and upper walls.
Cover: 99.35% visible, passed. "Floor no picture shows" lists nothing. What stays hidden is thin strips under door arches and the feet of four rock pillars.
No `scenery`, `notfloor`, `drop` or `tracing` was needed.

## The regeneration ticket
It asks for today's style guide. Nothing in the guide asks for another trim, so the ground under the later roles does not move. The handoff is brought to the guide instead:
- `open-ends` was wrong: it counted five open corridors. Four go on; the north one ends at a stone face about 6 yalm high. The new `north-ledge` says so, as F001 did.
- Holes: `open-drop` now gives the depth (about 16 yalm), the map below (151/1) and the rules that hold.
- The stone door _47n: an opening like any other (R-07).
- New: `built-or-natural` and `chambers`.

## Checked
- The trimmed picture against the game map: every corridor and chamber is there, and nothing the game map draws was removed.
- 3D views: all five corridor ends, the ring and both holes, the stone door from both sides, the idol chamber.
- Wall lines previewed: no roof left standing, no floor cut open.

## Remarks and findings
No remarks, and no open findings for this role.

## Unsure
- Whether people can jump down from 151/4 at the north ledge. The shape allows it, but the data does not prove it. If so, it is a one-way drop with a red arrow.
- The outer banks of the ring count as walkable in the data, but look steep in places. I left them in as floor.
- The north corridor's walls, and the ends of the west and east ones, have few traced lines. I tried no tracing settings; the floor's edge is clear there.
- `walls.html` is not in this folder, so I name W-11 and W-12 only as the other pages cite them.
""")
