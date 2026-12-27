import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The cave reads at once: hall, tunnels and small caves stand as on the game map, with true shapes, and the three passages to map 63/8 are open. The lava pools match the texture and leave every way free. No finding."
d['coverage']['I-9']+="; the ring's shelf (1.1 yalm) and the rock bulge at its north wall have no line, see the report"
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of map 63/10 (Lebros Cavern)

No finding. All 19 cells were looked at. lint, reach, doors, labels, leaders and decor-check are clean.

## Unsure of

- **Ring in the south-east (I-9, J-9, I-10, J-10) and west chamber (G-9, about 864,1151).** The cartographer's handoff `sunken-floor` calls the dip a slope. Measured, parts of it are a sharp step of about 1.1 yalm, some 6 px from the wall, seen in 3D as a low shelf round the middle rock. That is right at the limit of W-05 (about 1 yalm), and the height map is only exact to about 0.2 yalm. The walkable floor runs on across it, and the game map draws nothing. So I raised no finding; whether players can step up there was not tried in the game.
- **Two rock bulges at the ring's walls (about 1196,1170 and 1262,1196).** They rise 3 to 3.5 yalm, some 10 px long and 6 px deep. The data counts them as floor and the game map leaves them out, so no line was asked for.
- **Lava pools.** The game map draws none. They are right by the texture, and their ochre follows M-04. Whether players can stand in them is not known. `drops` lists their rims as having no line; the pools' own edge is that line.
- **Height tone.** The west caves lie about 10 yalm above the hall and the north-east one about 10 below, and the map hardly shows it. That is less than one step of tone (15 yalm) as mapgen sets it. The cartographer could set the heights closer if the editors want it to show.
""")
