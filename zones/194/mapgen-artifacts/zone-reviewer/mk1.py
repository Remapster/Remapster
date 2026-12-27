import json
c=[("F001","fixed","Amaryllis Tower stands under the central hall as a place label, spelled and styled as on 194/5 and 194/14."),
("F002","fixed","Amaryllis Tower stands under the caves as a place label, spelled and styled as on 194/1 and 194/14."),
("F003","fixed","Lilac Tower stands above the middle chamber as a place label, clear of every wall and in the style of the other maps."),
("F004","fixed","Marguerite Tower stands under the south chamber as a place label, clear of every wall and in the style of the other maps."),
("F005","fixed","Dahlia Tower stands under the large hall as a place label, clear of every wall and in the style of the other maps."),
("F006","fixed","The six circles are gone; the platforms now read as on 194/1 and 194/2."),
("F007","fixed","The twelve circles are gone; the platforms now read as on 194/1 and 194/2."),
("F008","open","Nearly: it is two circles now, in the right place and size. The inner one is still darker and heavier than on the other three maps: tower-dome-top has the class rm-s-building, and dome-top on 194/2 and 194/3 and machine-top on 194/4 have rm-s-decoration. Give tower-dome-top the class rm-s-decoration; tower-dome is right."),
("F009","fixed","The two stair lines are gone; the round chamber shows only its wall and the dome, as on 194/3 and 194/4.")]
json.dump({"format":"remapster-review-delta/1","summary":"All six maps now show the name of their tower, in one style, and the platforms are drawn alike. The passages and floors are as they were in r0, and fit. One blemish is left: the inner circle of the dome on 194/5 is darker than on 194/2, 194/3 and 194/4.","new":[],"changes":[dict(id=i,status=s,why=w) for i,s,w in c]},open("out/review-delta.json","w"),indent=1)
open("out/report.md","w").write("""# Zone review r1, zone 194 (Outer Horutoto Ruins)

Looked at the five changed maps, and compared the names, the platforms and the domes between the maps. The floorplans did not change, so the passages are as in r0: open and in line on both sides.

**Fixed:** F001 to F007 and F009. **Open:** F008 (low). **New:** none.

F008: the dome on 194/5 has the right two circles, but the inner one has the class rm-s-building where the other maps have rm-s-decoration. The decorator could not see 194/3 and asked for this comparison. It is one class on one shape.

## Unsure of

- **Tower names.** They are place labels beside the drawing. The game map prints them under the title, where mapgen now writes "Map #1" and so on. The editors may prefer them there.
- **Dome size.** The outer circle has r 7 on 194/2 and r 8 on the other three. That cannot be seen at normal size, so I did not raise it.
- **Map number.** 194/14 is titled "Map #6"; how maps are numbered is under discussion (E-04).
""")
