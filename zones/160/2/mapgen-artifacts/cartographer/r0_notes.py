import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='northwest-unreached':
        e.update(id='northwest-exit', applies_to={"box":[336,444,498,560]},
          text="Left out on purpose, by remark chamber-behind-exit-out: the round chamber and the tunnel west of the exit z4g8, though walkable.geojson has floor there. The map ends at the zone line at x 496; a short way in context runs on to x 464 and fades out (E-02).")
    if e['id']=='exit-label':
        e.update(applies_to={"box":[300,480,500,560]},
          text="The round chamber under the label and arrow of exit z4g8 is gone. The way now ends at x 464, but the arrow still starts at about x 404 and the name stands further west, so both can move east, close to the end of the way.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The hard end at y 448 is gone with the whole chamber: remark chamber-behind-exit-out asks for its floor and walls to be taken out. Instead the way runs on from the zone line at x 496 to x 464 in context (floor-9), and compose fades its floor and sides there.","changed":["floor-1","floor-9","wall-tcd937","wall-t81565"]}],open('out/replies.json','w'),indent=1)
p='out/report.md'; r=open(p).read()
def sub(a,b):
    global r
    assert r.count(a)==1,a; r=r.replace(a,b)
sub("There were no findings and no feedback.","""This run changed one place, the exit to the Sacrificial Chamber. The rest of the drawing is as it was.

## Remarks and findings
- chamber-behind-exit-out: done. The round chamber and the tunnel behind the zone line are out, floor and walls. The map's floor ends at x 496, and a short way of 32 px runs on to x 464, where it fades out.
- F001 (the chamber's north end is cut off hard): settled by the same change, as that end is gone.""")
sub("The gate _4g0 with its true width, and the tunnel and round chamber northwest of it, which the game map leaves out.","The gate _4g0 with its true width, and the tunnel northwest of it as far as the exit, which the game map leaves out.")
sub("Four passages open, with a short way past each.","Four passages and the exit open, with a short way past each.")
sub("## Left out on purpose\n","## Left out on purpose\n- The round chamber behind the exit z4g8 (chamber-behind-exit-out), though the data has floor there.\n")
i=r.index("- West of the exit z4g8"); j=r.index("\n",i)
r=r[:i]+"- The name and arrow of the exit z4g8 now stand well west of the end of the way. That is the decorator's to move; the handoff says so."+r[j:]
open(p,'w').write(r)
