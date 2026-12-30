from pathlib import Path
import re
p=Path('out/report.md'); s=p.read_text()
def one(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
i=s.index('# Zeruhn'); k=s.index('## Remarks')
s=s[:i]+'''# Zeruhn Mines, 172/0, round r0

This run: one new remark, southwest-pool-is-water. There were no open findings. Only the southwest pool changed; the rest of the drawing is as the last run left it.

'''+s[k:]
one('## Remarks\n','''## Remarks
- southwest-pool-is-water: done. wall-11 and its pit mark are gone, and wall-t60681 runs round the pool again, on the points the remark gives. No wall line stands toward the tunnel. The floor ends there as before, so the water has its place. This overrules F004 of the last run. The handoff southwest-pit is replaced by southwest-pool-open, which asks the decorator for the water and its edge.
''')
one('- canal-bank-ledges: done. Six','- canal-bank-ledges: done in the last run and kept. Six')
one('- small-loop-rocks-closed: done in the last run and kept.','- small-loop-rocks-closed: done in an earlier run and kept.')
one('## Drawn, from the last run\n','''## Drawn, from the earlier runs
- The three raised shelves in the great chamber have a ledge along their edge and bare paper behind it (F003).
''')
s,n=re.subn(r'- Southwest pit, .*\n','- Southwest pool, (997, 1440): the wall round it is open toward the tunnel until the decorator has drawn the water and its edge. In the preview without them it is bare paper. The brief\'s water list does not have this pool, so a later run could take it for dry again; the remark settles it.\n',s); assert n==1
one('were not in the folder this time','are not in the folder')
p.write_text(s)
