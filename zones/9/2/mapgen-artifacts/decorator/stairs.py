import math,re,json
g={}
def add(a,i,p): g.setdefault(a,[]).append(f'<path id="{i}" data-layer="stairs" class="rm-s-stair" d="{p}"/>')
def f(v): return f"{v:.1f}".rstrip("0").rstrip(".")
def fan(name,angs):
  for n,a in enumerate(angs,1):
    s,c=math.sin(math.radians(a)),math.cos(math.radians(a))
    add("shaft",f"stair-{name}-{n}",f"M{f(1024+47*s)},{f(1024-47*c)} L{f(1024+56*s)},{f(1024-56*c)}")
fan("ring-north",[319.5+i*5.4 for i in range(16)])
fan("ring-east",[80,85,90,95,100])
fan("ring-south",[141.2+i*6.4 for i in range(13)])
fan("ring-west",[260,265,270,275,280])
for area,mx,my in (("northwest",0,0),("northeast",1,0),("southwest",0,1),("southeast",1,1)):
  X=lambda x:2048-x if mx else x
  Y=lambda y:2048-y if my else y
  for i in range(11):
    x=905+5*i; add(area+"-corridor",f"stair-{area}-low-{i+1}",f"M{X(x)},{Y(853)} L{X(x)},{Y(875)}")
  for i in range(11):
    y=902+5*i; add(area+"-corridor",f"stair-{area}-high-{i+1}",f"M{X(853)},{Y(y)} L{X(875)},{Y(y)}")
for i,y in enumerate([806,811,816,821,826,831]+list(range(848,950,5)),1):
  add("entrance",f"stair-entrance-{i}",f"M1269,{y} L1291,{y}")
s=open("out/decor.svg").read()
s=re.sub(r'<path id="stair-[^\n]*\n',"",s)
for a,l in g.items():
  s,n=re.subn(rf'(<g id="{a}"[^>]*>\n)',lambda m:m[1]+"\n".join(l)+"\n",s); assert n==1,a
css=open("style/tokens.css").read().strip()
s=re.sub(r'(<style id="rm-tokens">\n).*?(</style>)',lambda m:m[1]+css+"\n"+m[2],s,flags=re.S)
open("out/decor.svg","w").write(s)
p="out/labels.json";d=json.load(open(p));e,l=d["labels"]
e["arrow"].update(gap=38,length=108)
e["note"]="gamemap: printed at (1490, 706), left edge 1356. Two lines there lie across the grid line at y 704, so it sits in the row above, beside the arrow as printed"
l["label"].update(text="Elevator",align="center",offset=[128,-212.5],valign="middle")
l["leader"]={"attach":"bottom","points":[[128,-128]],"shape":"straight","start":"dot"}
l["note"]="brief: lift @091, down to map 9/0, named Elevator as E-10 asks. Not on the game map. The word is 88 px wide and the gaps between the corridors 86, so it stands outside the north-east corner, with a leader"
json.dump(d,open(p,"w"),indent=2)
p="out/handoff.json"
json.dump([
{"id":"elevator-added","for":["reviewer"],"text":"The game map draws the shaft as an empty circle and names nothing in it. Elevator is added on purpose (E-10): it marks lift @091 down to map 9/0. The word does not fit in the shaft, nor in the squares between the corridors (88 px wide, 86 px free), so it stands outside the north-east corner. Its leader has to cross the rings of the shaft and the corridor, more than N-11 allows; no way out of the shaft crosses fewer and leaves room for the word.","applies_to":{"box":[1003,796,1210,1045]}},
{"id":"exit-label-row","for":["reviewer"],"text":"The game map prints the two lines of the exit name across the grid line at y 704. The label sits just above that line, with the same left edge (N-05).","applies_to":{"box":[1354,600,1560,704]}},
{"id":"stairs-left-out","for":["reviewer"],"text":"The stairs of the shaft are drawn only where they show from above. Between the pieces they run under the balconies at 0, so the ring has plain floor there. In the entrance corridor the flight goes on north of y 806, where the way past the exit fades out; no lines are drawn in the fade.","applies_to":{"box":[964,776,1296,1084]}}
],open(p,"w"),indent=2)
