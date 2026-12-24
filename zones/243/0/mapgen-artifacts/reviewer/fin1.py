import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The three findings for the roles are fixed. The sunk embassy rooms are dashed under the plaza, so the way in from Upper Jeuno and the whole plaza read as open; the arc and the oval are smooth, and the embassy leaders end clearly in their rooms. Nothing new came up. Only the Upper Jeuno arrow, for compose, still touches the exit hall's south wall."
d["new"]=[]
d["changes"]=[
{"id":"F011","status":"fixed","why":"All six rooms and the three passages are dashed wherever the plaza covers them (wall-17 to wall-25), with their shape and door gaps kept; only the corners of rooms 432 and 434 past the plaza's edge are solid. The way in from Upper Jeuno and the east and west plaza read as open."},
{"id":"F012","status":"fixed","why":"Both lines of the arc and the oval's outer edge and rim read as smooth curves beside the outer rings, with the same course and ends. The notches and the inner line keep their corners."},
{"id":"F013","status":"fixed","why":"The San d'Oria dot stands clear in room 433 at (930, 1184), and the Bastok leader crosses the outline of room 431 once at (1043, 1287), away from the notch. Where svgq leaders still says the San d'Oria leader runs along the beds and the platform, it only crosses them at a slant."},
{"id":"F014","status":"open","why":"Unchanged: the arrow's tip at y 1424 still meets wall-16 at y 1426, and its wings lie on the dashed sides of the way. It is for compose, so no role can fix it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r1 of 243/0, Ru'Lude Gardens

F011, F012 and F013 are fixed, and nothing new came up. The map would guide a player. Only F014 is open, low, for compose: the Upper Jeuno arrow touches the exit hall's south wall.

## Unsure of

- **Sunk embassy rooms.** They are dashed now where the plaza covers them (F-07, L-05). R-04 speaks only of a room under another room; the editors may want to say there what holds under a plaza.
- **Height tone.** The plaza (0), the lower court (-9) and the hall's upper floor (5) have the same tone. By H-01 a map with little height hardly changes colour, so I raised no finding, but set heights might make the levels easier to tell apart.
- **Accepted.** Upper Jeuno's descenders cross the grid line y 1472, as there is no room above it. The g of Quadrangle stands 1.8 px from the court stairs, as the street is too narrow for more. The leaders cross more than the one line of N-11, as those of the game map do. The pillars stand where the texture has them (M-03).
""")
