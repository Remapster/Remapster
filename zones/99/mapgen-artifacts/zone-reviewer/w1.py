import json
c=lambda i,s,w:dict(id=i,status=s,why=w)
d=dict(format="remapster-review-delta/1",
summary="The passages now read as one set: each way goes on past its map's edge with its walls and is open on both sides, and the drop from 99/4 to 99/2 is marked on both. The tunnel between 99/1 and 99/5 has one style, and the small chambers are straight everywhere. One low point is left: the passage between 99/3 and 99/4 is dashed on one side and solid on the other.",
new=[dict(map="99/4",role="cartographer",cell="H-9",box=[1024,1178,1060,1190],ids=["floor-17"],severity="low",category="design",
title="The way to 99/3 has solid sides here and dashed ones on 99/3",
text="floor-17 now has data-covered=\"no\", so its sides go on solid. In the last review they were dashed, and 99/3 has set its side of the same passage (floor-5 there) to dashed to match. In 3D the corridor has a rock roof on both sides of the passage. Right: data-covered=\"yes\" on floor-17, so that both maps show the way dashed (E-02, Z-01).")],
changes=[
c("F001","fixed","All five ways go on 36 px with their walls and fade out. At the north one the drop from 99/4 has its line at y 780, which is y 588 on 99/4, the same place."),
c("F002","fixed","Both ways go on 32 px with dashed sides and fade out, and meet 99/2 and 99/4 at the right places."),
c("F003","fixed","The stairway is seen to run on north below the gallery, in line with the tunnel of 99/1. Its end does not fade; the map's reviewer has that as a finding for compose."),
c("F004","fixed","The tunnel is a covered way in paper colour with thin dashed sides, the same as its other half on 99/5."),
c("F005","fixed","All three chambers are straight with eight corners. I compared the statue room with the chamber above it on 99/2: the corners are cut by 10 px here and 9 px there, which nobody sees."),
c("F006","fixed","The north way is closed at y 896 like the west one, and nothing leads on from it any more."),
c("F007","fixed","Compared with 99/5: cuts of 7 px here and 6 px there, both with eight corners. The room is 26 px wide here and 30 px there, and joins its corridor without the short shoulders. That is too little to matter; they read as the same chamber."),
c("F008","fixed","The one-way stencil crosses the edge at (992, 588) and points north, to where 99/2 shows the lower ground."),
c("F009","fixed","The way goes on 32 px below the drop with its walls and fades out, where 99/2 has the same corridor."),
])
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r1, zone 99 (Castle Oztroja [S])

I looked at all six changed maps again, whole, and at both sides of the passages. All nine findings are fixed. One new one, low: the way from 99/4 to 99/3 has solid sides on 99/4 and dashed ones on 99/3.

## For the editors to decide

- **The one-way arrow at the drop from 99/4 to 99/2 has two sizes.** 99/4 has the stencil in its own size, 112 px long: its head lies on bare paper past the faded end of the way. 99/2 has it at half size, 56 px: it fits the corridor, with its head on the lower ground. The style guide asks for both, a stencil in its own size and a head on the lower level (E-09), and a corridor 12 px wide cannot have both. I raised nothing.
- **Dashed or solid sides past a passage.** Besides 99/3 and 99/4, some other passages also differ: 99/1 is dashed towards 99/2 and 99/6, and 99/3 towards 99/2, while the other side is solid. 99/5 is solid towards 99/1, which is dashed. compose decides this for each map by itself unless a role sets it. All corridors I saw in 3D have a roof, so one answer for the whole zone would be better. I raised only the passage where the two maps were set against each other by hand.

## What I am still unsure of

- **99/4, the arena and the label "Trap Floor".** The game map shows neither. I take both to be kept from the original; only the label has a note that says so. The trap floor on 99/1 has no label or sign.
- **99/6, the north way.** The game map still draws it. It is closed because the cartographer finds no exit or passage there in the brief and the 3D view shows nothing behind it.
- **The great hall of 99/1 and 99/2.** I did not test each climb that passages.json lists between the ring and the floor.
""")
