import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The ticket is carried out: the plank chamber has its small pond, filled green, and the ledge along the planks is gone. All doors, exits and passages are open, and the older remarks on ponds, rock steps and red arrows still hold. One new low point: the north and west edge of the small pond is as heavy as a wall, while the map's other shores are light lines."
d['remarks']={
"cartographer:ticket-2026-12-31":"followed: the pond is cut out of the floor at the brief's place (397,775), and ledge-43 along the planks is gone, as the game map leaves this chamber out and draws no line. The pond's edge is heavier than the other shores, which is a new low finding",
"decorator:ticket-2026-12-31":"followed: pond.plank-chamber fills the small pond with rm-f-pond, right up to its edge, and nothing else in the chamber changed"}
d['coverage']['C-6']+="; the low rock beside the planks (252 yalm2) is out of reach but not raised, and part of the same chamber, so it stays floor"
d['new']=[{"role":"cartographer","cell":"C-6/c3","box":[391,766,417,779],"ids":["wall-48"],"severity":"low","category":"design",
"title":"The edge of the small pond is as heavy as a wall",
"text":"wall-48, the edge of the pond in the plank chamber from (397,779) by (391,770) and (404,766) to (417,769), has the class rm-s-wall: full ink, 3 px. S-04 gives a pond inside the floor a thin edge, and the shores wall-41 to wall-47 of this map are rm-s-water_edge. On a pond of about 26 by 13 px the thick line stands out and reads as a wall or a basin. It marks no drop that needs a wall line either: the rock north of it lies at about -27.7 and the water at -28.5 to -28.0, and the planks west of it are a low platform without a line (W-05). Right: wall-48 in the class rm-s-water_edge, with the same points, so that floor and fill stay as they are. It needs no data-landing, as nobody walks into this water. The cave wall on the pond's south side stays a wall. The decorator asked the same in the handoff plank-pond-edge-heavy."}]
d['changes']=[
{"id":"F011","status":"accepted","why":"The water is a pond now, at the place the brief lists, and ledge-43 is gone as the ticket asks. It is smaller than I had asked for, and the reason is good: the ticket names a small pool, as on map 176/3, and the data has no water mark on the rock north of it, which lies a little higher. How far the water goes in the game stays the cartographer's question to the editor."},
{"id":"F012","status":"fixed","why":"floor-1, wall-41 and the fill pond.central all go by (1032,938), (1038,947) and (1043,959) now; no green shows on the floor side of the line."}]
json.dump(d,open(p,'w'),indent=1)
r=open('out/report.md').read()
routes=r[r.index('## Routes'):r.index('## Unsure')]
a="Open; the stage is plain floor now."
assert a in routes
routes=routes.replace(a,"Open; stage and planks are plain floor. The low rock east of the planks shows only by its colour now, and the small pond lies at its south end beside the steps, clear of the way.")
b="The five other ponds are not on it"
assert b in routes
routes=routes.replace(b,"The six other ponds are not on it")
r="""# Review r0 of the regeneration run, map 176/1, Sea Serpent Grotto

All 82 cells are looked at. The ticket is carried out by both roles: the plank chamber in C-6 has a small pond, filled green, and the ledge along the planks is gone. The older remarks still hold. F011 is accepted and F012 is fixed. One low finding is new, for the cartographer: the edge of the small pond is as heavy as a wall, while the other shores are light lines.

"""+routes+"""## Unsure

- **How far the water goes in the plank chamber (C-6).** The data marks only the strip at the south end, and stops at a cut there. The gravel looks the same farther north, but lies a little higher and has no mark. The north shore is the cartographer's estimate. An editor who knows the place should settle it, for map 176/3 as well.
- **Same chamber on map 176/3.** I cannot see that map from this folder, so I did not compare the two ponds or the planks' edge.
- **Planks without an edge line.** A rope fence, and in part an unseen wall, keep people off the low rock. The map shows only a change of colour there, so a player may think they can step down. The ticket and the rule on low platforms ask for it, so I raise nothing.
- **Small patches in M-13 to N-14.** Five or six patches of the same gravel have the water mark but are not in the brief's table of hollows. The cartographer asked the editor; I raise nothing until there is an answer.
- **The ponds that the game map does not show.** They rest on the floor data and the rule of 2026-12-31. I know of nobody who saw that water in the game.
- **Pond in M-10.** It is drawn up to the top of the drop, so the rock face between, about 10 px wide, shows as water. The head of the red arrow, smaller now, lies on the water. I find it readable.
- **Drops listed by the tool.** 24 edges of 1.0 to 1.4 yalm beside walked floor have no line. The five along y 652 are the plank stage and are meant. Several others lie at the rims of the ponds. I did not measure each one.
- **Loose end listed by lint.** ledge-45 ends free, as the remark asks.
"""
open('out/report.md','w').write(r)
