import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, tunnels, doors and ledges stand where the data has them, and nothing closes a way. What the ticket asks is not done yet: both red arrows are still at 0.45 of their size and touch the walls. New: exit z440, where the data says people only arrive, is drawn as a way out."
d['coverage'].update({
"F-7":"the way past z444 fades out softly, and its brown arrow starts at the road's end",
"G-7":"the bend and the small chamber are clean, both sides close",
"F-8":"the bone closes both sides of its gap and the gap is open; the rock steps along the north wall are narrow shelves that need no line (W-05)",
"G-8":"door _440 is open at its true width, the bone's east end sticks out of the wall as in the texture",
"F-9":"the south wall is clean, the crystal stands clear; the steps along the wall are narrow shelves, no line needed",
"G-9":"the hall's south-east corner closes cleanly"})
d['new']=[{"role":"decorator","cell":"J-7/d4","box":[1300,918,1420,1056],
"ids":["exit.zone_line:z440","exit.zone_line:z442"],"severity":"medium","category":"wrong",
"title":"Exit z440 is drawn as a way out, but people only arrive there",
"text":"The brief's table of exits marks z440 at (1313,928): people only arrive here; and z442: people only leave here. The map gives both the same brown arrow to Beadeaux, so a player would walk east to leave and could not. E-09 (2026-12-29): where people only arrive, no brown exit arrow stands, and the mouth of an exit marked for one direction has the red arrow in the direction people can go. The drops agree: they lead from door _441 into the hall and from the hall to z442. Right: no brown arrow at z440; a small rm-one-way at its mouth, near (1313,928) or a little further east where the tunnel is wider, pointing west into the map, in the middle of the floor. The floor is only 8 to 10 px wide there, so size 0.3 (L-06). The name Beadeaux and the brown arrow stay for z442, placed so that the name clearly belongs to that exit. z442 needs no second red arrow: one-way-south already points out through it. Also in: K-7, J-8."}]
d['changes']=[
{"id":"F005","status":"fixed","why":"Read the colours along both tunnels at high zoom: the floor has one even tone across y 895 and across x 1312. No band is left."},
{"id":"F006","status":"open","why":"Not done yet; this is what the ticket asks for. Both arrows are still at 0.45 (width 50.4), so their heads are about 9.5 px wide. one-way-south: its wings touch the west wall at (1179,882) and the east wall at (1188,884), with 9 to 10 px of floor between them. one-way-north: its right wing touches the east wall at (1250,864). Right: both at size 0.3 (L-06: width 33.6, height 12, x = X - 13.2, y = Y - 6.3), a head of about 6.3 px. Keep the anchors on the ledges: one-way-south at about (1184,877), pointing straight down the tunnel so that the head stays in its middle; one-way-north at about (1245,869), with the head clear of the east wall. That leaves close to 2 px on both sides (E-09)."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, Qulun Dome (148/0)

The ticket's change is not on the map yet: no role has rerun, and both red arrows still touch the walls at 0.45 of their size (F006, low). One new medium finding goes to the decorator: exit z440 has a brown arrow out, though the data marks it as a place where people only arrive. The faint band across the two tunnels (F005) is gone.

## Routes

- Exit z444 to the west hall, by F-7, G-7, G-8, F-8: open all the way, door _440 included.
- North half to south half of the west hall, by F-8, F-9, G-9: through the gap in the bone; it reads as the only way.
- Exit z440 to the north-east hall, by K-7, J-7, J-6: open to the pond, with one drop down into the hall. The brown arrow at z440 points the wrong way (new finding).
- North-east hall to exit z442, by I-6, I-7: one drop down, then out. The red arrow is too large for the tunnel (F006).
- East bank to west bank of the pond, J-6 to I-6: the picture shows water from wall to wall, see below.

## Unsure

- **The pond.** People arrive at z440, drop into the hall, and can leave only at z442, on the other side of the pond. So they probably wade through it, or have some other way across. The floor data has no walkable floor there and calls the water deep in places. Somebody should try it in the game: if people wade through, the two shores need the lighter line (S-04). I raised no finding.
- **The two ledges** are 1.3 to 1.7 yalm high, over the climb of 1.0. Nobody has tried in the game whether people can climb them at the sides. If they can, the red arrows are wrong.
- **One way at z440 and z442** comes from the data's marks alone; the directions of the two drops agree with it.
- **If F006 were the only finding**, the loop would end with the ticket undone, as a low finding does not send the map back. The new medium finding sends both to the decorator.
""")
