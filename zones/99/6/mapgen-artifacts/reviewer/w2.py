import json
p='out/review-delta.json';d=json.load(open(p))
d["summary"]="The three spurs of the round deck now have small red one-way arrows, with the narrow bright glow and the faded line of the ticket. The south gallery stays without an arrow, as the editors asked. Nothing new was found."
d["coverage"].update({
"H-8":"drop.spur-west and drop.spur-south cross the ends of their spurs, tails on the deck, heads on the lower level with room round them. The end lines fade in the glow. The rest is unchanged, no arrow at the south gallery.",
"I-7":"Unchanged: the low way north is closed at y 896, its dashed sides run to the garden.",
"I-8":"Unchanged: the bridge, the gallery's edge and the way east are clean.",
"I-9":"Unchanged: the corner tower is closed and the way to 99/1 and 99/2 fades out."})
d["changes"]=[{"id":"F005","status":"fixed","why":"drop.spur-west, drop.spur-north and drop.spur-south stand across the three end lines and point outwards. At size 0.3 each tail fits its spur and each head is clear of the gallery's edge. The handoff says that nobody has tried the drops in the game."}]
json.dump(d,open(p,'w'),indent=1)
p='out/report.md';s=open(p).read()
i=s.index("## Routes")
s="""# Review r1 of 99/6, regeneration ticket #441

F005 is fixed: the three spurs of the round deck have their red one-way arrows. Nothing new was found and nothing is open. The south gallery has no arrow, as the remark no-gallery-arrow asks.

## The ticket's arrow change (#334)

The three new arrows have the narrow, bright glow, and the lines they cross fade in it. The map has no two-way arrow, so the longer tail does not apply here.

"""+s[i:]
s=s.replace("The three spurs end without a reason: raised.","The three spurs end in one-way drops to the garden, now with arrows (F005).")
open(p,'w').write(s)
