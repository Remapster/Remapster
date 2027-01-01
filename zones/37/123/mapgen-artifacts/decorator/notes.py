import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='shaft-lift-open':
        e['id']='shaft-teleporters'
        e['text']=("The remark rim-pieces-pale calls both shafts teleporter shafts, so I no longer ask whether they are lifts, and there is no Elevator label (E-10). A teleport inside the zone and a place of arrival have no name (N-02): the east one is where people arrive from map 37/127, and the data names no target for the west one. If an editor says that one of them leads to another zone, it needs that zone's name. "
        "The paler rim lines there are the cartographer's and meant; I add nothing on them.")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False); open(p,'a').write('\n')
open('out/report.md','w').write("""# Decorator, map 37/123, round r0 (regeneration ticket)

No remarks and no findings for the decorator to answer.

**What changed under the decor:** the cartographer's drawing now has paler lines for the cut-off rim pieces of both teleporter shafts (remark rim-pieces-pale). I looked at both in the preview: no decor lies there, and nothing of mine had to change.

**Decor:** unchanged. The 12 free-standing pillars of the middle hall lie on their marks in the texture map, trim L0. Trim L1 has gaps in that hall, so it does not show all of them.

**Handoff:** the note on the shafts asked whether they are lifts. The remark calls them teleporter shafts, so I rewrote it (now shaft-teleporters). The other notes stay.

**Left out, with the reason**
- Labels: there is no game map, no exit to another zone, no room and no place name in the data. Teleports inside the zone and places of arrival have no name (N-02).
- Water: the brief lists none.
- Stairs: the ramps and slopes have a plain texture without steps.
- Red arrows: unseen walls guard the ledges of the corner halls and the balconies, and `stops.geojson` lists no drop. In the ramp halls the ramp leads back up.
- Marks on the shut gates: a gate that never opens is a wall line and nothing more (E-01).

**Unsure**
- Where the west teleporter leads. The data names no target. If it is another zone, that zone's name belongs beside it.
""")
