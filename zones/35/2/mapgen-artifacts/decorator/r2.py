import json
json.dump([{"id":"F005","reply":"fixed","text":"The four ovals are taken out, so the hall is plain floor like the same halls on 35/1 and 35/3.","changed":[f"hall-column-{n}" for n in (1,2,3,4)]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
a,b=r.split("## Drawn",1)
a="""# Decorator, 35/2, round r2

## Findings
- F005, fixed: the four columns in the hall north of the central shaft are taken out, as the same halls on 35/1 and 35/3 show none.
- F002, fixed in r1: the eleven rings have no fill and are open on the side of their ramps.

There were no remarks.

"""
b=b.replace("- Decorations: the four thick columns of the hall north of the central shaft.\n","").replace("shaft and hexagons, nor the columns.","shaft and hexagons.").replace("## Left out\n","## Left out\n- The four thick columns of the hall north of the central shaft (F005).\n")
open('out/report.md','w').write(a+"## Drawn"+b)
