p='out/report.md'; s=open(p).read()
i=s.index('## Unsure')
head='''# Decorator, map 87/0, run of 2026-12-30, round r0

No findings. Three new remarks, all drawn as asked; the rest of the decor is as it was.

## Remarks
- inner-wall-ends: the four loose ends of the inner wall line now run level to the wall of the crossing and end on it.
- trestle-west-blocks: the two blocks at the west end of the long trestle are there, in outline and paper colour, over the trestle's ends and the cliff line.
- firewater-basin-round: the green basin is a plain circle of 56 px radius; the small pillar stays. The name Firewater Circle went up 3 px, as the wider basin came too close to it.

## Looked at, not changed
- Galkan Bridge, now shut by a barricade: its stairs and its name stay. They fit the changed floorplan.

'''
s=head+s[i:].rstrip()+'''
- The texture shows only a short thin plank at each block of the trestle; the size of the blocks comes from the remark and the game map.
- The basin is about 6 px larger all round than in the data, as the remark asks.
'''
open(p,'w').write(s)
