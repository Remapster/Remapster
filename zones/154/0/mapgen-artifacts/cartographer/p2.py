s=open('scratch/build.py').read()
s=s.replace("tW[:7]","tW").replace("tE[:7]","tE").replace(''',
 W("wall-td25a0",tW[6:]),W("wall-t72966",tE[6:])''','')
open('scratch/build.py','w').write(s)
r=open('out/report.md').read()
r=r.replace("## Unsure","- Each side of the cave is one wall from exit to exit, so that no step shows where pieces meet: wall-te0278 has taken in wall-td25a0 and part of wall-taba06, and wall-taba06 has taken in wall-t72966.\n\n## Unsure").replace("- The two openings high in the wall of the round chamber are not drawn.\n\n","- The two openings high in the wall of the round chamber are not drawn.\n")
open('out/report.md','w').write(r)
