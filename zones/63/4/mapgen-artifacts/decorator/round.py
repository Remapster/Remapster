import re,json
p='out/decor.svg'; s=open(p).read()
for i in("west","east"):
    old=re.search(r'id="pillar-%s"[^>]* d="([^"]*)"'%i,s)[1]
    P=[tuple(map(int,q.split(','))) for q in re.findall(r'\d+,\d+',old)]; n=len(P)
    d="M%d,%d"%P[0]
    for k in range(n):
        a,b,c,e=P[k-1],P[k],P[(k+1)%n],P[(k+2)%n]
        d+=" C%d,%d %d,%d %d,%d"%(round(b[0]+(c[0]-a[0])/6),round(b[1]+(c[1]-a[1])/6),round(c[0]-(e[0]-b[0])/6),round(c[1]-(e[1]-b[1])/6),*c)
    s=s.replace(old,d+" Z")
s=re.sub(r'(id="pillar-\w+" class=")rm-s-decoration(" data-layer="water") data-unreached="1"',r'\1rm-s-water_edge\2',s)
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id'] not in('passage-sides-differ','hall-pillars-left-out')]
h.append({"id":"hall-pillars-drawn","for":["reviewer"],"text":"The two rock pillars in the lava are drawn for F002, from the texture map. The game map does not show them. Their outline is the thin shore line of the lake (rm-s-water_edge), as nobody reaches them.","applies_to":{"box":[878,1026,980,1100]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{"id":"F002","reply":"fixed","text":"Both rocks are left free in the lava, traced from the texture map, each with an outline (pillar-west, pillar-east) in the thin line of the lake's shore. 63/2 is not in this sandbox, so whether the line's strength matches wall-15 to wall-18 there is not checked.","changed":["lava-west","lava-east","pillar-west","pillar-east"]}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace("map 63/4 Lebros Cavern, r0\n\nThere were no remarks and no findings.","map 63/4 Lebros Cavern, r1\n\nThere are no remarks. F002 is fixed: the two rock pillars in the lava lake are now left free in the lava, each with an outline.")
r=r.replace("- The two rock pillars in the lake: the game map does not draw them and nobody reaches them.\n","")
r=re.sub(r"- The ways past two passages.*\n","- The outline of the two pillars is the thin line of the lake's shore. 63/2 is not in this sandbox, so the match with its rocks is not checked.\n",r)
r=r.replace("in the same fill.\n","in the same fill.\n- The two rock pillars in the lake, from the texture map (F002).\n",1)
open('out/report.md','w').write(r)
