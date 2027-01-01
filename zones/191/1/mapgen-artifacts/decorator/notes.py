import json
p='out/handoff.json';h=json.load(open(p))
for e in h:
    if e['id']=='pools-not-on-game-map':
        e['text']="The ten hot pools come from the texture; the game map draws none. They fill the holes the cartographer left in the floor. The rocks beside them are now the cartographer's outlines, wall-108 to wall-123 (W-08), so the decor's own four rocks (rock.north, rock.south, rock.west, rock.south-west) are gone. Where a rock is the shore, the pool's thin edge stops and the rock's line closes the pool, on purpose. The small puddles are left out: they are tiny, and the floor lies over them."
    if e['id']=='geyser-ways-drawn':
        e['text']="ledge-1 (J-3/c4), ledge-2 (H-9/d2) and ledge-3 (I-8/d4) each have a red arrow with a head at both ends (two-way.north-east, two-way.middle, two-way.east) and a small geyser, as remark geyser-ways asks: geysers carry players up there. The decor this run started from had the three arrows elsewhere, two of them smaller, 2 to 4 px from the walls but lying over their geysers. They are back at exactly the places and sizes of the remark, which says that glyph, arrow and ledge must not cover each other. There one wing of each arrow comes right up to the line of a wall, so the 2 px of E-09 are not kept; no place tried, down to 45 x 16 px, gave clear room on all sides at all three ledges. The geysers stand 5 to 14 px from the brief's markers on purpose: the remark measured the holes. ledge-4 (E-10/b3) and ledge-5 (F-12/d2) have no geyser and keep their one-way arrows. If ledge-1, ledge-2 or ledge-3 moves, the geyser stays on its hole and the arrow has to move."
h.append({"id":"one-way-south-west-smaller","for":["reviewer"],"applies_to":{"box":[770,1485,850,1545]},"text":"one-way.south-west (F-12/d2) is now 95 x 34 px instead of 112 x 40, and its crossing point moved under 2 px, with the same angle. Remark geyser-ways says this arrow stays as it is, but its head touched the new boulder outline wall-93. It now keeps about 2 px from the boulder and the walls (E-09). one-way.west (E-10/b3) is clear of the new outlines and unchanged."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
open('out/report.md','w').write("""# Decorator's report, 191/1, r0

The cartographer closed the three notches and outlined the boulders and the rocks beside the pools. This is what that changed in the decor:

- **Rocks beside the large pools**: my four filled rocks are taken out, as the cartographer's outlines now show them. No rock is drawn twice.
- **Pool edges**: at all ten pools the thin edge stops where a rock is the shore. Before, it showed in slivers beside the rock's line. The water is unchanged.
- **One-way arrow at F-12/d2**: 15 % smaller and moved by under 2 px, same angle. Its head touched a new boulder outline; now about 2 px are free. The remark says this arrow stays as it is, so an editor may want to look.
- **One-way arrow at E-10/b3**: unchanged, clear of the boulders.

**Remark geyser-ways**: the three arrows with two heads were not where the remark puts them in the file I started from, and they lay over their geysers. I do not know who moved them or why; the move gave them more room from the walls. I put them back at the remark's places and sizes. The geysers already stood right.

Stairs and both exit labels are unchanged. Nothing of the decor stood in the closed notches.

I looked at the whole preview, and at zoom 8 at the five arrows and three of the ten pools. The checks of decor, labels and leaders are clean. There were no open findings.

Unsure:

- At the three geysers one wing of each arrow comes right up to a wall line, and the geysers are less than 1 px from arrow and ledge. Arrows clear of both would have to be much smaller than the remark's.
- The light border of the arrows pales the ledges beside it. This is F003, for compose.
- The geysers are very small on the whole map, as the remark asks.
- The game map draws no pools or rocks. The pools stay, as the ticket says.
""")
