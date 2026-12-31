import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The cave reads well: every way is open, the walls join, and both passages fade out open. The two hollows across the big chamber are now ponds in the pond colour, and the chamber walls end on their rims, so the ground between them is the only way past. Nothing new is raised."
d["remarks"]={"cartographer:pit-meets-wall":"followed","cartographer:hollows-with-water":"followed"}
d["new"]=[]; d["changes"]=[]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review 0, map 173/4

- Both remarks of the ticket are followed. hollows-with-water: wall-1 and wall-2 have no pit mark, and water-pool-1 and water-pool-2 fill them with the pond colour up to the line. pit-meets-wall: the chamber walls end on both rims, with no floor behind. The unseen walls in the data run along the same rims.
- No new finding, and none was open.

## Routes

- Passage to 173/2 to the west chamber: E-7, E-8, E-9, F-9. Clear; the chamber is a wide bend, closed in the south.
- West chamber to the big chamber: F-8, F-7, G-7, G-8. Clear; pools 5, 6 and 7 leave the way open.
- Big chamber to the south chamber: G-8, G-9. Clear; a dead end that closes at its pools.
- Big chamber, west part to east part: H-7, H-8. One way only, between the two ponds. It reads as open.
- East part to the junction and the passage to 173/1: I-8, J-8, J-7, I-7, I-6. Clear.
- Round the east end: J-8, K-8, K-7, J-7. Clear; a loop back to the same tunnel.

## Unsure

- The two ponds have the full wall line as their edge, the other 23 pools the thin pond edge. The remark asks for the line to stay, so it is no finding.
- Whether the pools on the zone's other maps have the same pond colour cannot be seen from here (Z-01).
- The game map draws only the south pool of the 23 small ones. The others come from the data.
- The drops check lists two spots, at (1416,946) and (1428,960). In the heights and the texture they are the edge of the coral shelf there. I did not look at them in 3D.
""")
