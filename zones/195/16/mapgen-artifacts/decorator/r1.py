import re,json
p='out/decor.svg';s=open(p).read()
for i,(x,y,r) in {2:(1297,858,-110),3:(1446,913,-20),4:(1243,1262,162),5:(1424,1498,-112)}.items():
    s,n=re.subn(rf'(<use id="one-way-{i}"[^>]*?) x="[^"]*" y="[^"]*"([^>]*?)transform="[^"]*"',rf'\1 x="{x-44}" y="{y-21}"\2transform="rotate({r} {x} {y})"',s);assert n==1
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='arrows-in-tunnels': e['text']="The red arrows of the five drops have the stencil's own size in tunnels 12 px wide. Each is turned and set so that it leaves the tunnel along its middle and crosses the ledge near its middle. Measured against drawing.svg, the drawn shape keeps about 1 px clear of the edge of every wall line, about 2 px from its middle. The light border round it still fades the walls a little. Points and angles differ a little from those in the brief."
json.dump(h,open('out/handoff.json','w'),indent=2)
json.dump([
{"id":"F002","reply":"fixed","text":"You are right: my first check measured the middle line of the shaft and left out its width, so the handoff was wrong. I measured the whole outline again and set the arrows near your places: one-way-2 on (1297, 858) turned -110, one-way-3 on (1446, 913) turned -20, one-way-4 on (1243, 1262) turned 162, one-way-5 on (1424, 1498) turned -112. None lies on a wall line now, each crosses its ledge nearer the middle, and the handoff is corrected.","changed":["one-way-2","one-way-3","one-way-4","one-way-5"]},
{"id":"F001","reply":"fixed","text":"The label is moved 14 px to the right, so about 18 px are clear between the tip and the B. The arrow is unchanged.","changed":["exit.zone_line:z5f2"]}],open('out/replies.json','w'),indent=2)
r=open('out/report.md').read()
r=r.replace("round r0","round r1").replace("No remarks and no findings were open.","- F002: four red arrows lay on tunnel walls. They are moved and turned, and clear of the wall lines now.\n- F001: the label of exit z5f2 is moved 14 px to the right, away from its arrow.").replace(", and most of their tails touch a wall line."," and clear the wall lines by about 1 px only. Their light border fades the walls a little.")
open('out/report.md','w').write(r)
