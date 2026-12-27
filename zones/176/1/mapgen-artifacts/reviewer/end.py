import json
p='out/review-delta.json'; d=json.load(open(p))
d['changes']=[
{"id":"F002","status":"open","why":"the map still shows a fifth stair line between stairs.central-3 and stairs.central-4; it is for compose, so for the editors"},
{"id":"F003","status":"fixed","why":"drop.map2-ledge crosses the ledge with its tail on the upper way and its head on the ring's floor; the head keeps about 5 px from the walls on both sides"},
{"id":"F004","status":"fixed","why":"the five mounds stand on their discs in the texture and the data, all alike; mound-6 stands on a sixth disc of the same kind"},
{"id":"F005","status":"fixed","why":"ledge-43 runs as asked from the east wall along the planks to the stairs and on to the rock wall, and the stairs stay open"}]
d['summary']="The deck edge, the red arrow at the drop by map 176/2 and the six mounds are in and well placed. Two low points are left: the raised walkway of the south chamber has no arrows for the same kind of drop, and compose still adds one stair line too many in each climbing tunnel."
json.dump(d,open(p,'w'),indent=1)
p='out/report.md'; s=open(p).read()
i=s.index('- **Ponds.**'); s=s[i:]
a=s.index('- **One-way arrows.**'); b=s.index('- **Height tone.**')
s=s[:a]+"""- **One-way arrows.** Nobody has checked in the game whether people can jump down the 10 yalm drop in M-10, which now has its arrow, or off the walkway in the south chamber. I raised the walkway as a low finding, so that both drops are treated alike. If people cannot jump there, the finding falls away.
- **Plank deck edge (C-6).** The new ledge closes off the rock beside the planks. The heights show a drop of 1.1 to 1.5 yalm, but the floor people stand on drops only 0.87 yalm, so they can probably step back up. By the letter of W-05 the line could go, here and on 176/3. I accepted it, as both maps should look alike. An editor may decide.
"""+s[b:]
open(p,'w').write("""# Review r0 after the zone review, map 176/1, Sea Serpent Grotto

The 36 cells of this review are looked at. F003, F004 and F005 are fixed. F002 (low, for compose) is still open. One new low finding for the decorator: the south chamber's walkway has no red arrows.

## Unsure

"""+s)
