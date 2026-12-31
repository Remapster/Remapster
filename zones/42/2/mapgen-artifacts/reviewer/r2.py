p='out/report.md';s=open(p).read()
s=s.replace("`gone.md` says that nothing of the last map is gone.","`gone.md` lists only the walls of the four tunnels as gone from the last map, which F001 asked for.")
s=s.replace("The routes south of the cave are as","The routes from the ring on, to the west and south, are as")
open(p,'w').write(s)
