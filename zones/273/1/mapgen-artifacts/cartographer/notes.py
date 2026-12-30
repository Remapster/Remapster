import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='outer-rakaznar-gate':
        e['for']=['decorator','reviewer']
        e['text']="Settled by the editors' remark outer-rakaznar-opening: the way to Outer Ra'Kaznar leaves the west chamber at the built, carved front in D-8. The wall is open from (457,1019) to (470,1036), and floor-21 on context goes on about 33 px to the south-west, marked as covered, since the front and rock lie over it: its sides are dashed. This replaces F009, which had the chamber closed. The exit has no zone line; its name and arrow (E-04) belong at this opening, about (464,1028), pointing south-west. The unseen wall across it shuts the way only until the player has defeated Kumhau, so the gap is meant. The game map draws the chamber closed there."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
p='out/report.md'; t=open(p).read()
t=t.replace("# Woh Gates, map 273/1\n","""# Woh Gates, map 273/1

## Run of 2026-12-30, regeneration ticket, r0

- **outer-rakaznar-opening, done**: the wall of the west chamber is open at the carved front in D-8, from (457,1019) to (470,1036). A short way of about 33 px goes on to the south-west and fades out, with dashed sides, as the front and rock lie over it. The rest of the chamber's wall keeps its course. This settles what F009 had left open.
- **Ticket, exit to Outer Ra'Kaznar (#177)**: the opening is there; the name and the arrow are the decorator's. The handoff gives the spot.
- **Ticket, red arrows (#334)**: nothing in the drawing to change.
- Nothing else changed.

### Unsure

- How far the way goes behind the front: the data has no floor there and the game map draws none, so its length is the short piece of E-02.
""",1)
t=t.replace("- Whether the gateway at about (463,1028) is the way to Outer Ra'Kaznar. An editor has to settle it.\n","- Whether the gateway at about (463,1028) is the way to Outer Ra'Kaznar. (Settled above.)\n")
open(p,'w').write(t)
