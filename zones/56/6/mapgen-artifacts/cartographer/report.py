p='out/report.md'
s=open(p).read()
a=s.index('# Report'); b=s.index('## What is drawn')
s='''# Report, map 56/6, Periqia, r0 of the run of 2026-12-31

- ticket-2026-12-31: done. `data-unreached` is off wall-76 (F-7) and wall-85 (H-10), so the two lofts without a stair have lines as strong as those of the other lofts. This takes back what F002 asked for in the last run. Their shapes and floors are as they were, and nothing else in the drawing changed.
- The handoff entries `loft-no-stair-north` and `loft-no-stair-south` said that these lines are paler. They now say that they are as strong as the others, and why.

There were no open findings. The rest of this report is from the last run and still holds.

'''+s[b:]
o='are closed all round, with paler lines.'
assert s.count(o)==1
s=s.replace(o,'are closed all round, with lines as strong as the others.')
open(p,'w').write(s)
