import json
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('hut-stage-edge',)]
for e in h:
    if e['id']=='added-landmarks':
        e['text']="The furnace and four pillars in the upper hall, the crates on the south stage and the ladder at the cave's platform are in the data but not on the game map. Furnace: the one thing to find one's way by in the hall. Crates: stacked high, people walk round them. Pillars and ladder: asked for in F006 and F007, to match 164/2."
h.append({"id":"stages-without-lines","for":["reviewer"],"text":"The two low wooden stages, hut and south, have no outline on purpose: the cartographer took their ledges out by W-05, so my thin line along the hut stage (hut-stage-edge) is gone too. With ledge-10 gone, south-crates has the true width of the stack again; F003 is not open again by that.","applies_to":{"box":[968,868,1028,1088]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
open('out/report.md','w').write("""# Decorator, map 164/3, round r0 of the run of 2026-12-31

No findings or feedback were open for me. The run follows changes to the floorplan on master.

## Changed

- **Hut stage**: the thin line along its north-west side is removed. It only closed the outline of two ledges that the cartographer has now taken out (W-05), and alone it read as a stray stroke.
- **South crates**: about 2 px wider to the north-east, the true width of the stack. They had been narrowed for F003 to keep clear of a ledge that is gone now.
- The rest is as it was. The dashed sides of the way past the north gate touch nothing of mine.

## The map

- **Game map**: it prints no names and shows no water, landmarks or gold buildings. So there are no labels.
- **Stairs**: seven flights, where texture and heights both show treads: two at the west end, one from the west corridor down to the cave, two south of door _mk3, two on the way to the upper hall.
- **Landmarks**: the round stone furnace in the upper hall and its four pillars.
- **Decorations**: the crates on the south stage, the ladder at the cave's platform.
- **Left out**: the hut with its shelves and crates, loose crates and beds elsewhere: too small to read.

## Unsure of

- Whether the ladder looks like the one on 164/2, which is not in my folder.
- The furnace and the crates are not on the game map. They can go if the editors want only what it shows.
- The platform's edge has no red arrow, though the data lists a drop of 3.6 yalms there with no way back up. The ladder stands at that edge, and nobody is known to get onto the platform but by it. I could not tell whether players can climb it.
""")
