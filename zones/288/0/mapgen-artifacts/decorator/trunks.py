import json,re,subprocess
F=[f for f in json.load(open("findings.json")) if f["id"]=="F001"] if isinstance(json.load(open("findings.json")),list) else [f for f in json.load(open("findings.json"))["findings"] if f["id"]=="F001"]
t=F[0]["text"]; pts=[(int(a),int(b)) for a,b in re.findall(r"\((\d+), (\d+)\)",t.split("px):")[1])]
print(len(pts))
def area(x,y):
    if x>1240 and y>1400: return "southeast-glade"
    if x>1200: return "east-glade"
    if x>1100: return "center-east"
    if y>1340 and x>960: return "south-way"
    if y>1280: return "south-glade"
    if x>1030 or (x>990 and y>1150): return "center-east"
    if y>1140 and 780<x: return "center-west"
    if x>930: return "northeast-glade"
    if x>780: return "middle-glade"
    if x<700 and y>1100: return "southwest-glade"
    if y>1090: return "middle-glade"
    return "west-loop"
s=open("out/decor.svg").read()
s=re.sub(r'<path id="trunk-\d+"[^>]*/>\n?','',s)
ids=[]
for i,(x,y) in enumerate(pts,1):
    b=y+5; ids.append(f"trunk-{i}")
    e=f'<path id="trunk-{i}" data-layer="decorations" class="rm-f-tree rm-s-decoration" d="M{x-7},{b} Q{x-4},{b-6} {x-4},{b-16} L{x},{b-37} L{x+4},{b-16} Q{x+4},{b-6} {x+7},{b} Q{x},{b+3} {x-7},{b} Z"/>\n'
    g=f'<g id="{area(x,y)}"'; k=s.index(g); k=s.index("</g>",k); s=s[:k]+e+s[k:]
open("out/decor.svg","w").write(s)
json.dump([{"id":"F001","reply":"fixed","text":"A plain pointed trunk, 14 px wide and about 38 px high, now stands at each of the 37 places, its foot in the bite. It is the same drawing each time. No conifer was added.","changed":ids}],open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="trees": e["text"]=e["text"].split(" The other bites")[0]+" At the 37 places where the game map shows a bare trunk without a clear crown, a plain pointed trunk of one shape stands with its foot in the bite."
json.dump(h,open("out/handoff.json","w"),indent=1)
r=open("out/report.md").read()
r=r.replace("decorator, r0\n\nThere were no remarks and no findings.","decorator, r1\n\nThere were no remarks. F001 (37 bare trunks missing): fixed, each is drawn as a plain pointed trunk.")
r=re.sub(r"- The game map also shows many bare trunks.*\n","- The bare trunks have no stencil: they are one plain shape in the brown of the conifers.\n",r)
r=r.replace("## Unsure","- 37 bare trunks where the game map draws them.\n\n## Unsure").replace("no exits.\n- 37","no exits.\n- 37").replace("\n\n- 37","\n- 37")
open("out/report.md","w").write(r)
