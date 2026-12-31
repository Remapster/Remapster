import json
p='out/review-delta.json'; d=json.load(open(p)); c=d['coverage']
c['J-10']="unchanged, ways and the level cave mouth open; clean"
c['J-11']="unchanged, the pit's east end meets both walls; clean"
d['summary']="The map now has the new rule W-05: at all eleven cave mouths that people can only drop out of, a ledge line runs from side wall to side wall under the red arrow. All other cave mouths stay open, and every field can still be entered and left. The arrow to Leafallia starts a little beside its road; an editor placed it, so it stays."
d['remarks']={}; d['new']=[]
d['changes']=[
{"id":"F004","status":"fixed","why":"wall-72 to wall-82 cross all eleven mouths on the edge of the drop, each joined to both side walls, with the arrow on top and its tail on the cave side; the level mouths are still open"},
{"id":"F003","status":"accepted","why":"the label is marked by_hand, so an editor placed it and the decorator may not move it; the arrow starts about 10 px beside the road's end but still reads as its exit. The values the decorator worked out are in the report for an editor"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
s=open('out/report.md').read(); i=s.index('## Routes')
s="""# Review r1, map 267/0 Kamihr Drifts (regeneration ticket for W-05)

The map has the new rule now. F004 is fixed, F003 is accepted, and there is no new finding: nothing sends the map back. All 35 cells were looked at in r0, and the 29 that changed or lie next to a change again in r1.

## The new rule W-05

- At the eleven cave mouths people can only drop out of (F-8, G-9, H-7, H-8, I-8, H-9, I-10, G-10 twice, H-10, H-11) a ledge line, wall-72 to wall-82, runs from side wall to side wall under the red arrow. I looked at each at zoom 9.
- In r0 I measured the heights through all cave mouths but the crevasse's low way under the field (G-11). Only these eleven fall about 7 to 8 yalms, and `stops.geojson` has its drops at the same eleven. The others stay open.
- The line over the ice in J-7 and K-7 runs under its arrow too.

## For an editor

- **The arrow to Leafallia (F003)** starts about 10 px beside the end of its road. The label is marked as placed by hand, so no role may move it. The decorator worked out values that would put it right, not tried in a preview: anchor (731, 1450), label offset (-67, 56), the arrow unchanged.

"""+s[i:]
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("The arrow to Leafallia starts beside its road: F003, still open.","In by the drop at G-10 (857, 1228), out by the drop at G-10 (870, 1323). The arrow to Leafallia starts beside its road: see above.")
r("the arrow says down, but the mouth looks like an open way: raised.","line and arrow together now read as a drop, one way only.")
a=s.index("- **Where the arrows' tails"); b=s.index("- **The arrows in the cave mouths**")
s=s[:a]+"- **The arrows' tails** show only 1 to 3 px behind the new lines. At zoom 1 line and arrow run together into a small dark spot; from zoom 2 on they are clear.\n"+s[b:]
r("- Reach: two islands, both meant (the snow bank and the field behind the ice).","""- Reach: five places, all meant. The snow bank and the field behind the ice are as before. The tool does not count one-way drops, so it now also calls these three cut off; I followed the drops in their direction, and each has a way in and a way out:
  - the north fields (H-7, I-7): in at H-7, out at I-8;
  - the field at the west gate (F-8): in at F-8, out at G-9;
  - the south-west fields with the way to Leafallia: in and out at the two mouths in G-10.""")
open('out/report.md','w').write(s)
