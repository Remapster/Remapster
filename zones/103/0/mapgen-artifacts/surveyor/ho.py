import json
C="cartographer";R="reviewer";D="decorator"
def e(i,f,t,*b):
    d={"id":i,"for":f,"text":t}
    if b:d["applies_to"]={"box":list(b)}
    return d
json.dump([
e("hilltops-in-walkable",[C,R],"The walkable data counts the grass on top of the cliffs as floor, right to the square ends of the terrain. Seen in 3D it lies above steep cliffs with no way up that I found. Follow the foot of the cliffs beside the sand, not the outline of the walkable data. I marked it as no floor only over six tunnel mouths, where it hid the tunnel."),
e("tunnel-west-beach",[C,R],"Tunnel from the northwest dunes (mouth about 107,196) to the west beach (mouth about 91,219). The game map does not show it: a covered way. Its roof and the hill over its mouths are cut away in the trim.",90,195,110,222),
e("tunnel-konschtat",[C,R],"Tunnel between the southeast dunes (mouth about 356,293) and the area with the Konschtat Highlands exit (mouth about 372,300). The game map does not show it: a covered way. Roof and hill cut away in the trim.",355,290,374,310),
e("tunnel-gustav",[C,R],"Tunnel from the west beach (mouth about 58,245) that ends at about 68,250. The exit to Gustav Tunnel (z2v6) lies on it, at 62,252. Roof and hill cut away in the trim.",52,243,70,254),
e("tunnel-stubs",[C,R],"Two short tunnels off the bays, with mouths at about 163,287 and 291,294. Both end blind in the data, and no exit is listed there. Roofs and the hill over them are cut away: the pale gaps beside them are cut hill, not floor.",152,282,164,292),
e("tunnel-stub-siren",[C,R],"The second of the short tunnels, east of Siren Sands: see tunnel-stubs.",290,290,304,300),
e("west-beach-not-on-game-map",[C,R],"The beach in the west is real floor, reached by the tunnel, but the game map leaves it out.",44,184,96,260),
e("sand-behind-cliffs",[C,R],"Strips of sand at the ends of the terrain, behind the cliffs, with no way in that I found: 136-144,176-179; 280-288,192-195; 296-304,285-288; 336-360,240-248; 112-116,208-216. They look like leftovers of the terrain blocks, not places."),
e("siren-shore-line",[C],"The wall preview has no line along the cliff on the east side of the southeast bay, about 292,299 to 303,316. The cliff is there in the picture.",284,298,304,320),
e("outpost",[C,D,R],"The dark block at 242,234 is the guard house of the outpost, with its watchtower at 243,239. Both are kept, as the game map names the outpost.",237,232,245,240),
e("trees-removed",[R,D],"All palms, mangroves and shrubs are removed: their crowns hid sand. The game map draws palm groups; take their places from the game map. No floor lies on them."),
],open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Valkurm Dunes (103/0), surveyor, round r0

One trim, `dunes`, shows the whole zone. No floor people use lies over other floor, so it needs no second one.

## What is removed, and why

- **Trees and shrubs** (every `_kin_*` object): their crowns hid sand.
- **Tunnel roofs**: five boxes, each cut 3 yalms over the tunnel floor. Two tunnels join parts of the zone, one leads to the Gustav Tunnel exit, two are short and end blind.
- **Hilltops over six tunnel mouths** are marked as no floor. The data counts them as walkable, but they lie on top of cliffs. Without this the hill stayed over the mouths and cut each tunnel off from the sand.

A single cut over the whole map also passed the cover, but it removed the outpost's guard house and the cliffs east of Siren Sands. So the cuts are held to the tunnels.

## Result

The cover passes: 99.99 % of the target is visible, and no patch of floor is listed as missing. The tracing settings are the defaults.

## Remarks and findings

None on this map.

## Unsure

- Whether the hilltops really cannot be reached. I judged by the 3D view, not by a path. About 94 square map units are marked as no floor. The other hilltops still count as floor.
- What the two short tunnels are for: the data lists no exit in them.
- The cliff east of Siren Sands has no line in the wall preview. I did not try other tracing settings for it.
- The strips of sand behind the cliffs are taken for leftovers of the terrain, again by eye.
""")
