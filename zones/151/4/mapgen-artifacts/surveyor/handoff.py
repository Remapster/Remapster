import json
p='out/handoff.json'
h=json.load(open(p)); d={e['id']:e for e in h}
d['two-layers']['id']='two-trims'
d['two-layers']['text']="upper: the entrance corridor, the halls and rooms at about 72 yalm, the trap room, and the arena with every bridge, ramp and the north terrace. lower: the corridor at 55.8 yalm under the trap room, the arena ground, and the passage under the north terrace to the north corridor. The arena, and the corridors north and south of it, show in both pictures: they are one place. Until this run upper showed the ceiling of the north corridor (64 to 70 yalm); now it shows the floor there, 55.8 to 61.8, as lower does."
d['trap-room']['text']+=" The dark rectangle in the room (about 246.5 to 249.5 by 214.5 to 217) is the trap floor, door _478, shut in the data: plain floor, not a hole (R-07). The round thing north of it is a statue."
d['nests']['text']="The six half-round tops along the south half of the arena wall are nests built on the wall, about 73 yalm, 17 over the ground: no floor. Draw no floor on them. The cover says players reach them, but frame.json has the reach test off, so that is no evidence; in 3D no ramp or stair leads up to them."
h.append({"id":"north-corridor-lines","for":["cartographer"],"applies_to":{"box":[245,143,251,164]},
 "text":"The two side walls of the north corridor used to come from upper, traced at its ceiling (wall-t44d77, wall-t8023c). Those two traced lines are gone: lower's wall-ta9850 has both sides now. Its piece across the corridor at v 147 is the 6 yalm drop to map 2, a ledge and no wall; the floor runs on north of it."})
h.append({"id":"ground-kinds","for":["cartographer","reviewer"],"applies_to":{"box":[227,163,269,204]},
 "text":"For F-01 and W-02, as seen in the pictures: the arena's ground at 56 yalm is earth with grass, in the open. Its bridges, ramps, middle platform and terrace, and all corridors and halls, share one bare tan floor texture, with walls of rubble masonry."})
h.append({"id":"slopes","for":["cartographer","decorator"],"applies_to":{"box":[245,143,251,292]},
 "text":"The entrance corridor falls from 71.8 yalm at v 272 to 62.8 at v 290, and the north corridor climbs from 56 at v 162 to 61.8 at v 148. In the 3D view of the entrance corridor I see a smooth slope and no steps; I did not look for steps in the north corridor from the side."})
json.dump(h,open(p,'w'),indent=2)
open('out/report.md','w').write('''# Castle Oztroja 151/4, regeneration of 2026-12-27, round r0

The two trims of the last run stay, with one operation added.

Trims
- `upper`: entrance corridor, cross halls, four rooms, trap room (72 yalm), and the open-air arena with its bridges, ramps and north terrace.
- `lower`: corridor under the trap room (55.8), arena ground, passage under the north terrace, north corridor.

Why two: the trap room lies over the lower corridor, the terrace over the passage, and the open bridges over ground one walks on.

Changed
- `upper` now cuts the ceiling of the north corridor (box 244,143 to 252,163.6, above 63 yalm). Before, the picture and heights showed that ceiling, 64 to 70 yalm, where the floor is at 55.8 to 61.8. The cover could not tell, since that floor is in the target of `lower` only.
- Wall lines: `lower` is the same. In `upper` two lines, traced at that ceiling, are gone, and one changed by up to 10 px. `lower` has both sides of the corridor.
- `handoff.json`: the trims entry corrected, the trap floor, nests, corridor lines, kinds of ground and slopes added or made clearer.

Cover: passes, 98.45% of `upper`, 98.43% of `lower`, 98.36% of all floor, as before.

No floor: tops of six nests, two towers and the parapet; and ground data inside solid mounds (north bridge, steps, ramps, four buttresses). The six patches under "Floor no picture shows" are the nests.

The ticket's walls, exits, pits and labels are for the later roles. There was no feedback and no open finding.

Unsure
- The nests: the cover says players reach them, but the reach test was off for this map. That nobody can is judged by eye.
- The game map draws nothing north of about v 226. The arena is kept, since it is in this map's data.
- The no-floor boxes at the ramps and steps also take in a little real ground at their edges.
- Whether the two sunk channels in the arena hold water: the data says so, the pictures show them dark, and the game map does not reach there.
''')
