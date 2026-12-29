import re,json
H={2:20,5:20,6:20,9:24,15:20,18:25,26:21,28:24,34:20,36:20,37:21}
p="out/decor.svg";s=open(p).read()
for i,h in H.items():
    def f(m):
        l,b=int(m[2]),int(m[3]);x=l+7;k=round(h*16/37);c=round(h*6/37)
        return m[1]+f'M{x-7},{b} Q{x-4},{b-c} {x-4},{b-k} L{x},{b-h} L{x+4},{b-k} Q{x+4},{b-c} {x+7},{b} Q{x},{b+3} {x-7},{b} Z"'
    s,n=re.subn(rf'(<path id="trunk-{i}"[^>]* d=")M(\d+),(\d+) [^"]*"',f,s);assert n==1
open(p,"w").write(s)
json.dump([{"id":"F002","reply":"fixed","text":"The ten trunks are now 20 to 24 px high instead of about 38, with the foot where it was. Each tip ends at or before the middle of the way, so a band of floor runs past it. trunk-18 is 25 px high and its tip ends at y 1276, below the south pit. The other 26 trunks are unchanged.","changed":[f"trunk-{i}" for i in H]}],open("out/replies.json","w"),indent=1)
h=json.load(open("out/handoff.json"))
for e in h:
    if e["id"]=="trees": e["text"]=e["text"].replace("a plain pointed trunk of one shape stands with its foot in the bite.","a plain pointed trunk of one shape stands with its foot in the bite. Eleven of them are shorter, 20 to 25 px, so that they do not close a narrow way or cover the south pit.")
json.dump(h,open("out/handoff.json","w"),indent=1)
q=open("out/report.md").read().replace("decorator, r1","decorator, r2").replace("plain pointed trunk.\n","plain pointed trunk.\nF002 (trunks that close a narrow way): fixed, ten trunks and the one at the south pit are shorter.\n",1)
open("out/report.md","w").write(q)
