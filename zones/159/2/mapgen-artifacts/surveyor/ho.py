import json
def b(*x): return {"box":list(x)}
C="cartographer";R="reviewer";D="decorator"
h=[
{"id":"gallery-over-hall","for":[C,R,D],"text":"The big hall has two levels. Trim ground shows its floor (-0.5) and the western corridor under the gallery (0). Trim gallery shows the gallery (8.5 to 9), its four curved stairs in full, and the two upper passages west and east to map 4. The upper western passage lies exactly over the lower western corridor: two ways, one above the other. The game map draws only the lower one.","applies_to":b(272,303,336,337)},
{"id":"stairs-cut","for":[C,R],"text":"In trim ground the four stairs of the hall are cut at 2.9 yalms, so each shows as a short stub with a dark end. The dark end is no wall or pit. Take the stairs from trim gallery.","applies_to":b(294,303,322,337)},
{"id":"east-passage-gallery-only","for":[C,R],"text":"The upper passage east of the hall, at 9 yalms, is removed from trim ground on purpose: at the hall's floor there is no way out on that side. It is in trim gallery.","applies_to":b(325,316,336,324)},
{"id":"pillars-hall","for":[C,D],"text":"Pillars stand in the hall. The trims cut them, so they show as rings or dark discs; they are no holes in the floor.","applies_to":b(294,300,322,340)},
{"id":"garden-pond","for":[C,D,R],"text":"The garden has a real pond at -2 with lily pads round its western side, though the game map shows plain ground there. The thin branches over it are tree roots, not walkways, and the small niches in the wall are not floor.","applies_to":b(208,243,230,269)},
{"id":"cave-ends","for":[C],"text":"The four ways with purple ground at their ends are natural caves reached by stairs; the rest of the map is built.","applies_to":{"feature":"caves"}},
{"id":"stray-corners","for":[C],"text":"Small dark pieces beside the round crossings are tops of corner walls left by the cut, not floor.","applies_to":{"feature":"round crossings"}},
{"id":"cornices-not-floor","for":[R],"text":"The cover still names a patch at 1289,1072 px: it is the cornice along the corridor walls, 4 to 6 yalms up, marked as not floor. The same holds for the other cornices, lintels and wall tops of the data's level 1.","applies_to":b(304,252,324,292)},
{"id":"removed-shapes","for":[R],"text":"The trims remove no shape the game map draws: only ceilings, the dome, lintels and the upper parts of pillars."}]
json.dump(h,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 159/2, Temple of Uggalepih, round r0

Two trims. The cover passes: ground 99.3 %, gallery 100.0 %, all floor 98.6 %.

- **ground**: corridors, cells, garden, kitchen, altar room, caves and the floor of the big hall. Ceilings go 3 yalms over the floor. Fixed cuts take the gallery and the door lintels.
- **gallery**: the gallery round the big hall at 8.5 to 9 yalms, its four stairs and the two upper passages to map 4. It needs its own trim because it lies over the hall and over the western corridor. The rest of the temple is dropped there.

**Not floor**: cornices, lintels and wall tops, ledges on pillars, and the wall niches of the garden. The data counts them as floor. They are left out by box and height, 562 square map units in all; without this the whole-floor share stood at 97.9 %.

**Wall lines**: previewed for both trims with the default settings. The gallery trim traced roofs elsewhere at first; since the drops it has 35 lines, down from 143.

**Remarks and findings**: none this round.

**Unsure**
- The pond of the garden: the game map shows no water, the 3D view does.
- The box for cornices (186 208 to 269 326, over 2.7 yalms) is large. I probed the floor under it at some points, not everywhere.
- Some stair flights have no side lines in the preview of trim ground. I left the settings alone; the cartographer has to add those walls.
""")
