p='out/handoff.json'
s=open(p,encoding='utf-8').read()
a="pointing down (north to south is the tunnel's side, so the head lies on the field, north of the line), and no brown exit arrow."
assert s.count(a)==1
s=s.replace(a,"pointing up the map: the tail in the tunnel, south of the line, the head on the field, north of it. No brown exit arrow stands here.")
open(p,'w',encoding='utf-8').write(s)
p='out/report.md'
s=open(p,encoding='utf-8').read().rstrip()
s=s.replace("- All six exits are open.","- All six exits are open (since 2026-12-30 all but the tomb tunnel at J-11, see the last part).")
s+="""

# Regeneration run of 2026-12-30, round r0

- tomb-tunnel-ledge (Bev): done. ledge-58, a natural wall, runs from the end of wall-14 at (1324, 1450) to the start of wall-10 at (1333, 1450). The tunnel behind it is as it was.
- Checked before drawing: the field is at about 10 yalms, the tunnel's floor at 18 to 19.7. The height map shows broken rock between them and no smooth slope, and the 3D view shows the opening part way up the cliff. The data marks this exit as arrival only, and its simulated walker gets down there but not back up.
- `reach` now says that exit z2t8 cannot be reached. That is right and stands in the handoff as meant. The arch at (960, 1428) is the way into the tomb.
- The decorator is asked for a small red one-way arrow, pointing north, and no brown exit arrow there.
- Nothing else in the drawing was changed. The loose ends and small drops the checks list are in parts of the drawing this run did not touch.

Unsure:
- Nobody has tried the drop in the game: that people can jump down there comes from the data only.
"""
open(p,'w',encoding='utf-8').write(s)
