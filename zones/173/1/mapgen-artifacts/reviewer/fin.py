import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The change of the ticket is in the map: four small red arrows cross the gallery ledges into the low hall, each with its tail on the gallery and its head in the hall. They belong there, as no stairs or ramp in the hall lead back up to the galleries; the way back is a tunnel round by J-8, K-9 and I-10. All ways are open, and no new fault was found."
d["remarks"]={"decorator:ticket-2026-12-31":"followed: judged as the tunnel case of E-09. The ledges fall about 5 to 6 yalms, and the steps in J-8 lead out of the hall to a tunnel that comes back round, not up to the galleries. Each of the named ledges has its arrow."}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of the run for ticket #1836, map 173/1

The map has what the ticket asks for: four small red arrows on the gallery ledges, at C-9, F-8, F-9 and G-9. There is no new finding.

## The ticket's question: do arrows belong here?

Yes. E-09 leaves the arrow out only where stairs or a ramp in the same hall lead back up. Here they do not:

- **The drop**: the galleries lie at about 5 to 5.5 yalms and the hall at about -0.5 to 0.2, measured at three of the arrows. At drop-gallery-south-west, (772, 1118), a flat boulder at about 1 yalm lies at the foot, so the fall there is in two steps, about 4 and 1.4 yalms.
- **The way back**: the steps in J-8 lead out of the hall into the tunnel. From there one walks by K-8, K-9, J-9 and I-10 to the south gallery, and over the bridge at F-8/G-8 to the north one. That is a way round, as in Mount Zhayolm.

This takes back what my last report said: that the steps in J-8 are the hall's own way up, so no arrow is needed.

## Routes

All were walked again on the finished map.

- Zeruhn Mines to the main hall: O-7, N-6, M-6, L-7, K-8, J-8. Open all the way; the steps in J-8 read as steps, not as a wall.
- Main hall to map 2: I-8, G-9, E-9, D-9, C-9, B-9, A-9. The hall runs on under both bridges, and the floor between the two ponds is open.
- Zeruhn Mines to the south gallery and the spring cave: K-8, K-9, J-9, I-10, H-9, G-9, F-9, E-9, F-10. Open; the cave is a dead end with pools and the clam.
- South gallery to map 3: F-9, over the bridge at F-8/G-8, E-8, D-8, C-8. Open.
- North gallery to map 4: D-8, D-9, C-9, over the bridge at B-9/C-9, B-10, C-11. Open.
- Galleries down to the hall: C-9, F-8, F-9, G-9. Each arrow shows the way down and leaves floor free on both sides.

## Unsure of

- **E-09 for this hall**: if an editor counts the steps in J-8 as a ramp in the same hall, the four arrows go, and those on map 173/2 may need the same look.
- **Map 173/2** is not in this folder, so I could not compare the size and look of its arrows.
- **The bridges' sides** can be dropped from too and have no arrow. The bridges are only about 13 px wide, and the ticket asks for the gallery ledges, so I did not raise it.
- **Two small stones**, at (525, 1248) and (1165, 1120), are left out on purpose (handoff left-out-rocks), at the lower limit of W-08. I did not raise them.

Reports: lint, reach, labels, leaders and decor-check are clean. The doors report's `_4t0` is the giant clam and needs no opening. The drops report lists 46 spots without a line, 4 of them with a line just off; the other 42 are 2 yalms or less. I read only the tallest 16 and did not go to each spot.
""")
print(len(d["coverage"]))
