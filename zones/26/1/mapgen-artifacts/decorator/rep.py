p='out/report.md'; s=open(p).read()
s=s.replace("2026-12-30, round r0","2026-12-30, round r1",1)
s=s.replace("## Checked\n","## Round r1\nThe cartographer drew the stone pier beside the south ramp (F006). Nothing of the decor touches it, so the decor and labels stayed as they were. The pier is a wall outline of the floorplan and needs nothing from me.\n\n## Checked in r0\n",1)
open(p,'w').write(s)
