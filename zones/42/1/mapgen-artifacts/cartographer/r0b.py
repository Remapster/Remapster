import json
p="out/handoff.json"; h=json.load(open(p))
e=[x for x in h if x["id"]=="west-way-closed"][0]
e["text"]+=" Known difference: the game map draws the two sides of the way behind the gate, fading out; they are left out on purpose."
json.dump(h,open(p,"w"),indent=2)
p="out/report.md"; s=open(p).read()
s=s.replace("ends on the gate's line.\n","ends on the gate's line. The game map still draws the two sides of the way behind the gate, fading out; ours leaves them out on purpose (E-11).\n",1)
open(p,"w").write(s)
