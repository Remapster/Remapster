p='out/report.md'; s=open(p).read()
s=s.replace("\nCHECKS\n","\n`svgq.py finish`: lint, reach and doors are clear, all 6 doors open. Drops names four steps of 1.1 yalm at -19 to -20 yalms, one in each lift room: those are the shaft bottoms under the cages, which are not drawn (lift-rooms in the handoff).\n")
open(p,'w').write(s)
