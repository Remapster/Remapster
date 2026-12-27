import json
C,R,D="cartographer","reviewer","decorator"
def h(i,f,b,t): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
H=[
h("fort-way",[C,R,D],[272,120,284,151],"New exit to Fort Karugo-Narugo [S] (rows 1 and 37 of the table in brief.md). From the field a tunnel runs under the rock from about (273, 150) to (279, 146.5): a covered way. Then the way is open to the sky and goes north through a gate at (280, 141.6), two stone towers with an arch over the road. The trim cuts the rock over the tunnel and drops the arch, so the white patches beside the tunnel are cut rock, not floor, and their straight sides are no walls. Walkable floor ends at about v 134, past the gate. The game map draws none of this."),
h("towers-closed",[C,R,D],[184,128,310,344],"The three towers, at (204, 132), (188, 340) and (304, 256), have no walkable floor inside and no stairs here (rows 3, 4, 5, 33 to 35 and 39 cover their places and the gone exits). They are solid landmarks people walk round, so the room, door and stairs of the original go. The trim tower-stairs of the original is gone, and field shows the tower tops. The game map draws all three."),
h("closed-ways",[C,R,D],[172,116,384,270],"Yagudo walls and gates close three ways that are open in the original: south-west at about (192, 231), north-east at about (332, 120) and east at about (351, 231). The pictures and the game map still show the ways behind, but nobody can reach them: by E-11 the map ends there with a wall. The brief lists this floor under 'Floor no path reaches'; it should not be drawn as floor."),
h("port-tunnel",[C,R,D],[285,324,298,332],"The way to Port Windurst is gone (row 38). Walkable floor ends at the gate, at u 288.3. The dark tunnel behind it still shows in the picture and gives wall lines: leave them out and close the wall at the gate. The game map draws a short stub there."),
h("waters-tunnel",[C],[317,271.5,321,282],"The way to Windurst Waters [S] stays open. The trim cuts the tunnel's roof; walkable floor ends a little past the gate, and the rest shows only how the way goes on."),
h("west-cave",[C,R,D],[206,299,214,303],"The exit of this cave is gone (row 36), but the game's data still has walkable floor to its end at u 206.5, joined to the field. So it stays as a covered way with a closed end, without name or arrow. The rock over it is cut; the white beside it is no floor."),
h("outpost-tower",[C,R,D],[254,200,258,204],"The outpost of the original (guard_house and its walls) is gone. In its place stands one solid stone tower, tr_win_01, about 4 map units wide (row 2). Nobody can enter it. The game map draws no building here."),
h("craters",[C,R],[186,155,337,344],"The small dark round spots in the field are craters (win_bgat). In the five probed, at (253, 205), (254, 197), (269, 323), (270, 326) and (310, 243), the floor is walkable, 1 to 4 yalm deep. They are most of the new ground in rows 2, 3, 6 to 10, 12 to 17 and 19 to 30, though in rows 6 to 8, 15 and 20 the new things are Yagudo walls and towers. The trim removes none. Whether any is drawn is for the cartographer to judge."),
h("trees-dropped",[R,D],[160,110,360,350],"The trim drops the trees and palms, whose crowns hid the field; the game map draws some of them. The untrimmed picture shows where they stand."),
]
json.dump(H,open("out/handoff.json","w"),indent=1)
open("out/report.md","w").write("""# Survey of 95/0, West Sarutabaruta [S], round r0

One trim, `field`. Cover passes: 99.98 % of the walkable floor shows, and no patch of 20 square map units or more is missing. No feedback and no findings this round.

## What changed against the original's trim

- `tower-stairs` is removed: its target holds no walkable floor here, since the three towers are closed.
- The cuts over the three towers are removed: they opened white holes where there is no floor. The towers now show whole.
- The cut over the tunnel to Port Windurst is removed: that exit is gone.
- The trees have other names here (`_sal_w04_h`, `_sal_w06_h`, `_sal_w03_h`), so these join the drop. Before that the cover was 97.3 % and failed.
- New: a cut over the rock tunnel to Fort Karugo-Narugo [S], and a drop of the arch of its gate.
- Kept: the cuts over the cave in the west cliff and over the tunnel to Windurst Waters [S].

The wall lines use the default settings; I looked at them in the preview.

## Unsure

- `west-cave`: its exit is gone, but the data still has walkable floor to its end. I kept it.
- `craters`: I probed five, not all. None is removed; whether they are drawn is open.
- `closed-ways`: the game map and the brief show the land behind the Yagudo walls. By E-11 it should be left out.
- The two towers of the fort gate still hide about 3.5 square map units that the data counts as floor, inside or under them. I took it for no real floor and left the towers standing.
""")
