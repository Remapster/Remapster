import json
p='out/review-delta.json'
d=json.load(open(p))
d['summary']="The cave net is complete and true to the data: every tunnel, chamber and dead end is there, all ways are open, and all five exits fade out with their arrows and names. The shading is wrong at three of the five cliffs that cross a way, and the label Yorcia Weald covers a short piece of wall."
d['new']=[
{"role":"compose","cell":"H-9/c3","box":[982,1134,1080,1170],"ids":["ledge-t57022"],"severity":"medium","category":"wrong","title":"The low dead end is paler than the high floor, and the cliff's shadow lies on the high side",
"text":"The dead end west of ledge-t57022 lies at about -20, the floor east of it at -10 (height map). The map shows the reverse: the dead end is the lighter floor, #edd095 against #eac883, and the shadow falls east of the ledge, on the high floor. Right is: the dead end no lighter than the floor east of it, and the shadow along the west side of the ledge, as at ledge-t104ca. No path reaches this floor in walkable.geojson, so its height may be taken from something else; the cause is not confirmed. The drawing itself is right there."},
{"role":"compose","cell":"E-4/a3","box":[586,508,622,546],"ids":["ledge-t18f58","ledge-t3b72e"],"severity":"medium","category":"missing","title":"Two cliffs have no shadow at their foot",
"text":"At ledge-t18f58 the floor drops 10 yalms, from -20 in the north to -30 in the south, but the floor has the same colour on both sides of the line. H-06 asks for a soft shadow on the lower ground along every drop. Without it the line reads as a wall that shuts the way to Woh Gates. Right is a shadow south of the line, as at ledge-t5a176. Also in: D-13, at ledge-t3b72e on the way to Dho Gates, where the low side is the west one."},
{"role":"decorator","cell":"I-8/c2","box":[1128,977,1364,1022],"ids":["exit.zone_line:z7i8","wall-t7d3e2"],"severity":"low","category":"readability","title":"The label Yorcia Weald covers a piece of wall-t7d3e2",
"text":"The letters 'or' and their glow lie over the wall of the hall near (1172, 995), and the Y stands on the hall's floor; N-06 wants a label clear of every wall. The handoff yorcia-label is right that the 42 px label has no clear spot near the exit: I found the next one near (1630, 982). Measured in the rock pocket below the road's end, about 180 px of width is free from x 1180 to 1360 at y 976 to 1004, and the letters are about 225 px wide now. N-03 allows the next smaller type; at 34 px they would be about 182 px wide, which only just fits. Try that. If it does not fit or an exit label cannot be smaller, leave the label where it is and say so."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0 of 270/1, Cirdas Caverns

The map is complete and follows the data. I compared the drawn floor with the texture map by script as well as by eye: apart from the river and the pressed southern edge, no difference is worth raising. Three findings: two for compose (medium), one for the decorator (low).

What I am unsure of:

- **Shading at three cliffs.** The fault is plain to see, its cause is not. All three lie beside floor that no path reaches in the data, so they may have one cause.
- **Yorcia Weald.** I know no surely better place. A smaller type would only just fit, by my measurement, and would make this exit label differ from the other four.
- **Height tone.** The floors at -30, -20 and -10 have the same colour. One step of tone is 15 yalms here, and the style guide says a map with little height hardly changes colour, so I raised nothing. The editors may want the three levels to differ.
- **Southern loop (G-15, H-15).** Its south wall lies up to 14 px north of its true place, so that it stays inside the frame. I accept that: the loop reads right.
- **River.** The game map shows plain ground there. Water rests on the surveyor's reading of the picture and on the watercraft marker; I agree with it.
- **Drops.** The tool lists 274 drops without a line. I did not look at each one. The tallest agree with the hanging roots and ceiling pieces the surveyor names in the brief, and none shows as a step across a way.
""")
