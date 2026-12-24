import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage'].update({"F-10":"start of a cliff bow on the high land as on the game map, clean","G-10":"crossing of the southern ways open on all sides, covered way follows the data under the land, clean","G-11":"dead end of the south-west covered way, dashed round, right"})
d['summary']="The map is close to finished: ways, crevasses, mesas, ledges and covered ways sit on the data and the game map, all three exits can be reached and the labels are clear. One thing stands out: the way beyond the Uleguerand exit is drawn without sides, so its arrow seems to start from nowhere. Two small cliff faults remain."
d['new']=[
{"role":"compose","cell":"F-7/b1","box":[756,840,792,858],"ids":["floor-13"],"severity":"medium","category":"readability","title":"The way beyond the Uleguerand exit cannot be seen","text":"floor-13, the way past z344 from (759, 848) to (787, 850), shows only as a faint patch with hard edges. It has no thin sides and no fade: map.svg's context.sides holds the ways past z340 and z342 and none for this one, and the fade mask has pictures for those two only. The arrow at (788, 838) therefore starts from bare paper, and the exit reads as a closed ledge. Right, as E-02 has it and as the other two exits show: thin sides along floor-13, fading out at its east end."},
{"role":"cartographer","cell":"E-7/d2","box":[672,866,692,886],"ids":["wall-t7e1b3","floor-1"],"severity":"low","category":"correctness","title":"The cliff's spur at (681, 883) is drawn as floor","text":"The rock stands out from the cliff here to a tip at about (681, 883): the height map has it at 38 yalm against 11 on the snow round it, mg view shows solid rock down to the snow, and the game map draws the bulge too. The line runs about 7 px behind it, along (677, 875) and (681, 876), so solid rock lies on the floor side. The walkable data runs in under the rock, which is likely why. Right: the line goes from (674, 871) round the tip near (681, 883) and back to (689, 873), and the floor's edge goes with it."},
{"role":"cartographer","cell":"J-7/d4","box":[1322,936,1346,984],"ids":["wall-33","wall-34"],"severity":"low","category":"missing","title":"The cliff breaks off between wall-33 and wall-34","text":"The game map draws one cliff here: from wall-33's west end it bends down over the covered way and runs on into wall-34. The drawing leaves out the part between (1337, 940) and (1329, 978), where the trim's box cut the rock away. The texture map shows the cliff on both sides of that box, and the other cliffs over covered ways, wall-23, wall-31 and wall-35, are drawn across. Right: one line from (1337, 940) by about (1328, 950) and (1325, 962) to wall-34 near (1332, 976), as on the game map. Also in: J-8."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0, map 112/0 (Xarcabard)

One medium finding for compose, two low ones for the cartographer. All 39 cells were looked at.

## What I am unsure of

- **Barricades on the snow.** Nine or so, about 15 by 35 px each with the stones round them, are left out, as on the game map. The last generated map drew them. W-08 draws free-standing things when they are big, M-03 leaves the choice to the game map; I followed the game map and raised nothing. The editors may see it otherwise.
- **The spur at (681, 883), E-7.** The walkable data goes in under this rock, while the height map, the 3D view and the game map show solid rock. I went by the rock.
- **The Uleguerand exit, F-7.** The way beyond has no thin sides in map.svg. I did not find out why compose left them out for this exit alone; the ledge drawn over the way may have to do with it.
- **Castle Zvahl's towers** are left out, as on the game map. The last generated map had them.

## Checks

- reach: all three exits can be reached. Three islands are parts of covered ways that a cliff on the land above crosses; the fourth, at (1152, 855), is a sliver where two lines meet.
- lint: the free ends are outer cliffs, ledges that run out into a slope, and the step at (1002, 911).
- drops: I looked at the tallest in the list, not at all 460. They are the sides of the road past z340, the barricades and loose stones, the ledge over the Uleguerand way, and the spur at (681, 883).
- labels, leaders, decor-check, doors: nothing to raise. "Beaucedine Glacier" is spelled as on the game map; exits.json has "Beaucidine".
""")
