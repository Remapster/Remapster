import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The six rock ledges on the arena's slopes have their lines, and the passage to 56/3 is dashed like the other three. The ticket's changes at the four cave rocks are still there, and all ways are open. Only the missing shadow at the foot of some ledges is left, low and for compose."
d["changes"]=[
{"id":"F007","status":"fixed","why":"ledge-31 to ledge-36 stand on the six steps of the height map, within 1 to 3 px of my points. Their ends are tapered and open, and one can walk round each, also between ledge-33 and the north wall."},
{"id":"F008","status":"fixed","why":"The sides past floor-6 are dashed and fade out, as at the other three passages."},
{"id":"F005","status":"open","why":"No change: the ground at the foot of ledge-7 (991,878) is still #e5c17d, and the same as before at ledge-12, ledge-15 and ledge-20. The new ledges show it too: at 992,943, below ledge-34 with its drop of about 2 yalm, the ground is #e4c17d with and without the line, so it got no shadow (H-06). Also in: H-8 and H-9, ledge-31, ledge-32, ledge-33, ledge-35 and ledge-36, where the low side is no darker to the eye than before the lines came."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
r=open('out/report.md').read()
r=r[r.index('## Routes'):]
r=r.replace("On the arena's slope I raised the missing ledges.","Walked again in r1: the new ledges on the slope read as short rock steps one goes round.")
r=r.replace("The sides of this passage are raised.","The sides of this passage are dashed since r1.")
r=r.replace("Joined round the pits and under the bridge.","Joined round the pits and under the bridge. Walked again in r1: ledge-31 to ledge-36 shut no way.")
r=r.replace("- lint: the four free ends (ledge-10, ledge-11, ledge-21, ledge-22) are the sides of the deck steps and right.","- lint: 16 free ends. Four (ledge-10, ledge-11, ledge-21, ledge-22) are the sides of the deck steps, twelve are the two ends each of ledge-31 to ledge-36. All are right.")
r=r.replace("The list does not name the six ledges I raised.","The list did not name the six ledges I raised in r0.")
a=r.index('- **The six ledges.**'); b=r.index('- **The passages.**')
r=r[:a]+"""- **The six ledges.** The game map does not draw them. Whether the game really stops people there has not been tried.
- **Four small rocks in the arena.** The cartographer asks in small-arena-rocks whether (990,928), (1057,926), (991,1121) and (1057,1121) need an outline. I measured the two northern ones: about 9 by 9 and 10 by 8 px. The dungeon page (W-08) says from about 10 px, so both answers fit it. I raise nothing and leave it to the editors.
"""+r[b:]
open('out/report.md','w').write("""# Review r1 of 56/5 (Periqia), regeneration ticket of 2026-12-31

F007 (six ledges in the arena) and F008 (dashed sides of the passage to 56/3) are fixed. The ticket's changes are still in place. F005 (shadow, low, for compose) stays open and now names the new ledges too. Nothing new.

"""+r)
