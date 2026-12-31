f='out/report.md'; s=open(f).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r("# Report: 275/4, r0\n\nFirst drawing of the map. There were no remarks and no findings.\n","""# Report: 275/4

## Run of 2026-12-31, round r0
- root-outline, done: the great root in the northeast hall of the south ring is one closed natural line (wall-13) on the eight points of the remark, 12 px across. The floor is taken out inside it, so bare paper shows. It has no hole or pit mark. The floor round it is whole, at least about 14 px wide to the nearest wall line.
- The handoff `root` now says this, and that the older landmark shape (F005) is not needed on top.
- Nothing else in the drawing changed. There were no open findings.
- Checked in the preview: the outline stays open inside, and all ways past it are free. `doors` and `reach` are fine. `lint` names the 14 door jambs, as before. `drops` names 36 places beside walked floor without a line. I did not go through them one by one this time; the first 14 in its list are the tops of the arches at the chamber mouths.
- Unsure: the outline sits about 1 px south of the middle of the dark spot in the texturemap. I kept the points of the remark, as all six chambers are to get the same outline.

The rest of this report is from the run of 2026-12-28, when the map was first drawn.
""")
r("- The root and the broken floor round it in the northeast hall of the south ring, and the stepped platform in the west hall. Both are in the handoff.","- The stepped platform in the west hall; it is in the handoff.")
r("- The gap round the root could be a pit (W-12). It is a few px wide and mostly filled by the root, so it stays plain floor.\n","")
open(f,'w').write(s)
