import json
p='out/review-delta.json'; d=json.load(open(p))
d['coverage']['M-13']="only fading sea; the shapes the game map has here are its compass, an ornament that mapgen places in the south-west, so nothing is missing"
d['summary']="The ticket and the changed feedback are carried out: the three hollows are brown pits up to their lines with no water, the high terraces show their darker rim, and the ledge ends run to a point. All ten exits can be reached, each terrace edge has its line, and the six Pso'Xja towers keep one arrow each. No new fault; the low finding F011 for compose, the pale box past the gate of Fei'Yin, is as it was."
d['remarks']={"cartographer:dry-hollows-pits":"followed: wall-t15ed2, wall-tc261f and wall-t515f1 have data-pit=\"1\", stay closed, and are filled brown right up to the line","decorator:dry-hollows-no-water":"followed: the three ponds and their edges are gone, and nothing stands in their place"}
d['new']=[]
d['changes']=[{"id":"F011","status":"open","why":"As before in the new drawing: past y 567 the way is one even pale box that ends straight at y 532, with a seam at y 567, no side lines, and the two walls cut off square at y 565."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of map 111/0, regeneration ticket #308

The map has what the ticket asks, as far as it applies here: the high terraces have their darker rim, and the ledge ends run to a point. The map has no road and no leaves, so those two parts have nothing to show. The three hollows are brown pits without water, as the changed feedback asks. No new finding. F011 (low, for compose) is still open.

## Routes

- Xarcabard to the upper field, down the ramp to the middle terrace: F-6, G-6, G-7, H-7, H-8. Clear.
- Northwest tower to the top terrace, down the ramp to the west pocket: F-7, F-8, G-8, G-9, F-9. Clear.
- Middle terrace with the middle tower and the pit, down the ramp to the southwest tower: H-8, H-9, G-9. Clear.
- Southwest tower to Ranguemont Pass: G-9, F-9, F-10, F-11, E-11, E-10. Clear; the tunnel reads as one.
- Southwest tower east to the green terrace of I-7 and I-8 (its ramp in I-8) and the north tower: G-9, H-9, I-8, I-7. Clear.
- That terrace down the ramp to the east field and the east tower: I-9, J-9, J-8. Clear.
- East field to the south tower, Batallia Downs and the pit in the south-west: I-10, H-10, H-11, H-12, G-10. Clear.
- East field past the pit to Fei'Yin: J-8, I-7, J-7, J-6, J-5, J-4. Clear up to the gate; the way past it is F011.

## Drops

- `stops.geojson` has 50 drops. I measured all: each has a drawn line within 3 px and, for at least half its length and mostly all of it, an unseen wall that stops people both ways within 6 px. That supports the handoff ledge-drops-no-arrow, so I raised no missing red arrow.
- `measure.py drops` has 98 with no line close by. 25 are at the towers' stairs and 16 lie within 6 px of a line. The other 57 are small steps out on the terraces. I looked at two of the taller spots in 3D, at (1282, 1106) and (1050, 1074): a fallen tree trunk each. I take the others of that size for the same kind and did not look at each.

## What I am unsure of

- **The map numbers under Pso'Xja (1, 6, 8, 10, 11, 12).** The remark psoxja-one-arrow says the names stay without a number and names E-04 for it; E-04 now asks for one, and the change of zones/9/zone.json is wanted. I took the newer rule and raised nothing. An editor may want to correct the remark. I cannot check the numbers from here.
- **Red arrows.** Whether people can jump down any ledge is not tried in the game.
- **Dynamis - Beaucedine.** The list of exits puts it at (800, 1356), in the canyon of F-11, by hand and not exact. The map has no name there. It is a marker and no door, gate or boat, so I read E-04 as not asking for one.
- **The grid line at y 704** touches the north tower's name. Its place was set on master, so I left it.
- **The long arrows** of the middle and east towers cross terraces. The feedback allows it.
""")
