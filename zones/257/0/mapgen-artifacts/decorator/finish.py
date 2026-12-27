import json
q='out/decor.svg'; s=open(q).read()
m='<path id="houses.sw"'
if 'houses.library' not in s:
    s=s.replace(m,'<path id="houses.library" data-layer="decorations" class="rm-s-decoration" d="M848,1296 L848,1375 L915,1375 M848,1352 L784,1352 L784,1445 M864,1375 L864,1487"/>\n<path id="houses.auction" data-layer="decorations" class="rm-s-decoration" d="M966,1373 L992,1373 M996,1372 L996,1498"/>\n'+m)
    open(q,'w').write(s)
p='out/handoff.json'; h=[e for e in json.load(open(p)) if e['id'] not in('labels-on-sea','labels-moved','esplanade-label')]
def e(i,box,t): return {'id':i,'for':['reviewer'],'applies_to':{'box':box},'text':t}
h+=[
e('labels-as-before',[190,380,1910,1840],"All eleven labels and their leaders stand at the positions the remark labels-as-before gives. Names on the sea and long leaders are meant: the remark goes before N-06, N-10 and N-11. The leader of the Cafe des Larmes crosses the northern houses and the street, the Peacekeepers' passes the corner of the block at (749,886). Three differ, as the remark asks: Celennia Memorial Library in two lines, Coronal Esplanade in the door type, the residential arrow with gap 68 and length 64."),
e('house-lines-back',[784,1296,996,1498],"houses.library and houses.auction are new: house lines of the game map that were left out while the two names stood there."),
]
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F017","reply":"fixed","text":"The planter's east side now runs down x 978 from y 1037 to 1068, on the lawn's own line. One even line is left.","changed":["fountain-planter"]}],open('out/replies.json','w'),indent=2)
open('out/report.md','w').write("""# Decorator report, 257/0, r0

This round:
- labels-as-before: every label and leader stands at the position the remark gives. As it asks, Celennia Memorial Library is in two lines, Coronal Esplanade has the door type, and the residential arrow starts south of the gold building (gap 68, length 64).
- F017: the fountain planter's east side lies on the lawn's line at x 978.
- The house lines south of the library and beside the Mog House building are back. They had been left out only because two names stood there.

Kept:
- F001: the arrow to Rala Waterways lies in the covered way, x 712 to 736, and the leader's dot on the quay before it.
- F002: the square tower leaves the ramp's round bay open.

Unsure of:
- The leader of the Peacekeepers' Coalition passes over the corner of the block at (749,886), and that of the Café des Larmes crosses several house and street lines. Both have the course the remark gives.
- The dot of the Eastern Auction House is 9 px from the building's east side, as the remark gives it.
- The ferry building's gold shape: the game map's icon hides most of it.
- The pool by the square tower: only the game map shows water there.
- The basins have the pond colour; on the game map they look like the sea.
- The sea's edge north of (1250,237) and south of (1150,1972): the models end there.
- The palms on the lawns are left out, as they are too small for the stencil.
""")
