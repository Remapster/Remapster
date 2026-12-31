import json
p='out/handoff.json'; h=json.load(open(p)); D={e['id']:e for e in h}
del D['bent-exits']
D['ledges']['text']=("Lines across the tunnels are banks 2 to 3.5 yalms high, measured in the height map, not stray walls. Full width: (1052,1118), (1378,1055), (928,668), (1053,744); the game map draws the first two. Half width, with a way past beside them: (1111,1178), (1303,1061). "
"stops.geojson has all four full-width ones as drops people get down but not up: down to the south-west at (1052,1118), (928,668) and (1053,744), down to the north-west at (1378,1055). At (1052,1118) another way leads back round. E-09 asks for a red arrow at each. From a simulated walker, not tried in the game.")
D['pond']['text']+=" stops.geojson has an unseen wall along that edge, (1053,1296) to (1063,1322), which stops people both ways: nobody gets into the east half."
D['banks']={"id":"banks","for":["decorator","reviewer"],"applies_to":{"box":[895,1222,956,1344]},"text":
"Remark bank-upper-step: the two raised banks beside the shrine now have two ledges each, the lower one along the foot (ledge-5, ledge-6, unchanged) and the upper step inside it (ledge-7, ledge-8), each about 2 yalms high. One end of each line stays open on purpose, where the slope turns gentle: lower at (941,1232) and (913,1297), upper at (913,1249) and (929,1327). People can walk up there, so these are no one-way drops and need no red arrow. lint reports the open ends as loose."}
D['exit-roads']={"id":"exit-roads","for":["decorator","reviewer"],"text":
"Remark exit-roads-shorter: the ways past the four exits run straight on and end open where the game map ends them. The bends behind, though the data has floor there, are left out on purpose. This replaces the bends that finding F001 asked for. Open ends, for the exit arrows: G-6 (z1wc) at (922,799), going east; H-8 into G-8 (z1wi) at (942,991), going west; I-8 into J-8 (z1wg) at (1238,993), going east; E-7 into E-6 (z1wo, Halvung) at (673,806), going north. Arrows and names placed for the old ends no longer fit."}
D['exit-roads-context']={"id":"exit-roads-context","for":["reviewer"],"text":
"The context floor of three of these roads starts 9 to 15 px before the exit (floor-3 at y 841, floor-5 at x 977, floor-6 at x 1204). With 20 to 26 px of context, compose drew no sides past the exit; with about 33 px it does. The open ends are where the remark puts them."}
D['wall-banks']={"id":"wall-banks","for":["decorator","reviewer"],"text":
"No line on purpose: the low grassy banks at the wall of three chambers, (870,985), (1062,1050) and (1370,987), which reachable.geojson has as out of reach. They are about 2 yalms high in all. Where they fall in one step they are at most about 10 px wide; where they are wider, the fall is split in two steps of about 1 yalm or less (W-05). The game map draws none of them."}
json.dump(list(D.values()),open(p,'w'),indent=2)
open('out/report.md','w').write('''# Cartographer, map 68/3, round r0 (regeneration)

No open findings. Two remarks, both done. The rest of the drawing is as the last run left it.

## Remarks

- **exit-roads-shorter**, done. All four ways run straight on past the exit and end open: G-6 at x 922, G-8 at x 942, J-8 at x 1238, Halvung at y 806. The floor and walls behind are gone, also where the data has floor. I compared each with the game map, and they end about where its roads fade. This replaces the bend asked for in F001.
- **bank-upper-step**, done. The upper step of both banks is a ledge (ledge-7, ledge-8) along the points given. The heights show a fall of about 2 yalms there. One point differs: the south one starts at (912,1314), not (912,1313), so that it sits on the wall. The lower ledges are unchanged.

## Chosen by me

- On three of the exit roads the piece that fades starts 9 to 15 px before the exit. When it started at the exit, it was too short and compose drew no sides on it.

## Checked, nothing changed

- stops.geojson: every drop in it already has its ledge, and its one unseen wall runs along the pond's edge.
- Out of reach: the low banks at the wall of three chambers, (870,985), (1062,1050), (1370,987). No line, by W-05: about 2 yalms high in all, and either narrow or split in two low steps. The game map draws none.
- svgq finish: exits and passages are fine. It lists five loose ends, which are the open ends of ledges, and drops at trunks, roots and a hollow of the great chamber, left out on purpose as before.

## Unsure

- The three banks at the chamber walls are close to the limit of W-05. If other maps of the zone draw the same banks, these should follow (Z-01); I cannot see those maps from here.
- The end chamber in the south-east (1066,1308) is still drawn as a pond; the surveyor calls it a pit.
- That the four full-width ledges work one way only comes from a simulated walker, not from the game.
- The ways past the passages at (1055,736), (960,672) and (1408,1056) are still approximate; the remark names only the exits.
''')
