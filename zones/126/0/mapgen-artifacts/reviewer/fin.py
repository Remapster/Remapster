import json
p='out/review-delta.json'
d=json.load(open(p))
d["summary"]="The way into Dynamis has its name, as the remark dynamis-name asks, with a clear leader to a dot in the middle of the way. The tower of the remark tower-hand-trace, its name and its leader stand as the remark describes them. Ways, coasts and the three exits are right, and there is no new finding."
d["remarks"]={k:"followed" for k in ["decorator:tower-front-view","decorator:tower-hand-trace","decorator:dynamis-name"]}
d["new"]=[]
d["changes"]=[{"id":"F012","status":"fixed","why":"Dynamis - Qufim stands on the plateau in I-7 and J-7, small and pale, clear of every line. Its dot at (1041, 892) is in the open way, and its leader crosses only wall-t14cca."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read()
i=s.index('## Routes'); j=s.index('## What I am unsure of')
r=s[i:j]
o="all ways between the plateaus open, also round the ends of the crystal chains."
assert o in r
r=r.replace(o,o+" The narrow way with the dot of Dynamis - Qufim, in H-7, stays open on both sides of it (this run).")
u=s[j:]
a=u.index('- **Dynamis - Qufim:**'); b=u.index('- **The crystal link')
u=u[:a]+"- **The name Dynamis - Qufim:** the pale ledge-3 lies between the end of its leader and the name. At normal size the two still read as one, so I raised nothing. The dot is 6 px east of the marker, which lies on the wall.\n"+u[b:]
o="- **Reach:**"
assert o in u
u=u.replace(o,"- **Leader of Dynamis - Qufim:** its dot is flagged as 4.7 px from a wall. The way is only about 9 px wide, so the middle is the best place. The slightly slanted upright part is no fault.\n- **Leader of Delkfutt's Tower:** ends just outside the tower, at the tip of the left spire, as the remark tower-hand-trace asks.\n"+o,1)
# the tower leader no longer crosses the cave
k=u.index("- **The leader of Delkfutt's Tower**"); l=u.index("- **Lower Delkfutt's Tower's arrow**")
u=u[:k]+u[l:]
s="""# Review r0 of map 126/0 (Qufim Island)

All 58 cells looked at. No new finding, and F012 is fixed, so nothing is open.

## The ticket

The way into Dynamis has its name. Dynamis - Qufim stands on the plateau east of the field, in I-7 and J-7, in the lettering of a door. A leader runs to a dot at (1041, 892), in the middle of the way.

## Remarks

- **dynamis-name:** followed.
- **tower-hand-trace, tower-front-view:** followed. The tower has all the parts the remark lists, and its leader ends at the tip of the left spire. I had no earlier drawing in the folder to compare its shapes with.

## Cells where only the game map draws something

B-2, C-2 and F-2 hold the game map's title banner and nothing else. Ours stands in the north-east, so nothing is missing.

"""+r+u
open('out/report.md','w').write(s)
