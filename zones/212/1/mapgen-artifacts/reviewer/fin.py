import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map shows the whole tunnel as the data has it: both exits and the passage to 212/2 are open, the walls join, and the names stand where the game map prints them. The four corner hollows are now small green ponds, as both remarks ask, and four boulders have outlines. The climb to Valkurm Dunes now gets lighter in shades; nothing new was found."
d['remarks']={"cartographer:pits-smaller":"followed","cartographer:hollows-with-water":"followed"}
d['changes']=[{"id":"F001","status":"fixed","why":"map.svg now has three tone shapes, tone.L0.b0, b1 and b2: the floor turns lighter in K-7 at about 25 yalm and again near the border of K-7 and L-7 at about 40, and stays light to the Valkurm Dunes exit."}]
d['new']=[]
d['coverage']['J-8']="the long tunnel and its foot in the chamber follow the rock; the two free rocks at (1298,983) and (1321,988) are left out: one is under 10 px across, the other a mound about 1.3 yalm high with a gentle south side (W-08)"
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 212/1, Gustav Tunnel (regeneration, 2026-12-31)

All 18 cells looked at. No new finding. F001 (no height tone on the climb) is fixed. The remarks pits-smaller and hollows-with-water are both followed: the points of wall-1 to wall-4 on the floor side are those of the remark, none has a pit mark, and each is filled with the pond colour up to its line.

## Routes

- Cape Teriggan to the west chamber: D-11, E-11, E-10, F-10. Clear, nothing raised.
- West chamber to the passage to 212/2: G-10, G-9. Open and fading out, nothing raised.
- West chamber to the east chamber: G-9, H-9, H-8, I-8. The ponds read as water in the corners and the boulders as rock to walk round; nothing raised.
- East chamber to Valkurm Dunes: I-8, J-8, K-8, K-7, L-7, K-7, K-6. The floor gets lighter as it climbs; nothing raised.
- Side ends at the ponds: J-9, H-9, G-10, G-9. Each ends at its pond, so it is clear why; nothing raised.

## Unsure of

- **Mound in J-8** at (1321, 988), about 12 by 7 px. It rises about 1.3 yalm over the floor, steep on the north and east, gentle on the south. I took it as a low mound people can walk over (W-08) and raised nothing; nobody has tried it in the game. The rock beside it at (1298, 983) is about 1.5 yalm high but only about 7 px across, under the size W-08 names.
- **Survival guide marker** at (1433, 857). It lies on the tunnel's west wall and may belong to the end chamber past the Valkurm Dunes exit, which is not drawn. Its height is still not checked. No finding.
- **Drops.** The tool lists 14 drops without a line, the tallest 1.7 yalm and none longer than 2.5 yalm. By their places they are the foot of the rock walls, low shelves and the end chambers. I did not check them one by one.
""")
