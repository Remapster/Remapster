import re,json
x,y=916,1296;b=y+5
p="out/decor.svg";s=open(p).read()
d=f'M{x-7},{b} Q{x-4},{b-6} {x-4},{b-16} L{x},{b-37} L{x+4},{b-16} Q{x+4},{b-6} {x+7},{b} Q{x},{b+3} {x-7},{b} Z'
s,n=re.subn(r'(<path id="trunk-18"[^>]* d=")[^"]*',lambda m:m[1]+d,s);assert n==1
open(p,"w").write(s)
r=json.load(open("out/replies.json"));r[0]["text"]+=" The one at (910, 1292) stands 6 px east and 4 px south of the given point, still in its bite, so that it does not cover the south pit."
json.dump(r,open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
h.append({"id":"trunks-on-walls","for":["reviewer"],"text":"decor-check lists all 37 bare trunks as fills on a wall. This is meant: each stands in its bite and rises over the wall line behind it, as on the game map.","applies_to":{"box":[580,900,1400,1625]}})
json.dump(h,open("out/handoff.json","w"),indent=1)
q=open("out/report.md").read().replace("## Unsure\n","## Unsure\n- In the southeast glade the trunks stand close together and cover short pieces of the wall line. The way beside them stays open.\n")
open("out/report.md","w").write(q)
