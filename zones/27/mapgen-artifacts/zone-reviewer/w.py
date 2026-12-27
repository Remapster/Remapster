import json
d={"format":"remapster-review-delta/1",
"summary":"The three maps fit together: both passages between 27/1 and 27/2 line up and are open on both, and the two ladder shafts between 27/2 and 27/3 stand at the same places. Pits, ladders and walls look as if one hand drew them. The sunken channels do not: 27/1 draws them, 27/2 leaves the same channels out.",
"new":[
{"map":"27/2","role":"cartographer","cell":"H-9","box":[1011,1088,1037,1139],"ids":["floor-16","floor-20","floor-21","floor-22"],
"severity":"medium","category":"missing","title":"The sunken channels have no lines, though 27/1 draws the same ones",
"text":"The sewer tunnels have a sunken channel along their middle, with a walkway on each side. Its bed lies at -1.1 yalms and the walkways at about -0.1 to -0.2, the same as in the southern tunnels of 27/1. There each long side has a line (rm-s-water_edge on walls, ledge-2 to ledge-6); here the tunnels are plain floor, so a player who comes from 27/1 takes them for another kind of tunnel. W-08 asks for one line along each long side of a sunken channel, from end to end, and Z-01 for one style for one kind of thing. Right: the same lines in the same class as on 27/1, open where channels meet and where steps lead in, with the floor left whole. By the height map the channels are: floor-21, x 1018 to 1030 from the room at (1024, 896) down to y 1228, y 1018 to 1030 west to the crossing, y 1146 to 1158 east to the room at (1280, 1152), and x 1146 to 1158 up to about y 1093; floor-16, the low part of the crossing and x 890 to 902 south to the hall; floor-20, x 1274 to 1286, y 378 to 390 and x 1402 to 1414 down to about y 442; floor-22, y 762 to 774 from about x 1352, x 1402 to 1414, y 890 to 902, x 1530 to 1542, the way to the room at (1664, 640), and y 1018 to 1030 east to about x 1606. The rooms at (1280, 256), (1024, 896), (1280, 1152) and (1664, 640) and the crossing have a sunken bed of the same depth, whose edge is the same drop. Also in: G-8, H-7, H-8, I-9, J-9, J-2, J-3, K-3, K-6, K-7, L-6, L-7, L-8, M-5, M-6, M-8."},
{"map":"27/2","role":"decorator","cell":"I-9","box":[1144,1088,1160,1098],"ids":[],
"severity":"low","category":"missing","title":"The steps into the channels are not drawn, though 27/1 has them",
"text":"Where a channel begins, a few steps lead down into it. 27/1 draws them as stairs (stairs-channel-west, stairs-channel-east); here they are missing. The texture and the height map show them at about (1152, 1092), (886, 1160), (1408, 444), (1350, 768) and (1608, 1024). Right: three rm-s-stair lines across the climb, as wide as the channel, as on 27/1 (F-08), once the channel lines are there. Also in: G-9, K-3, K-6, M-8."}],
"changes":[]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
open('out/report.md','w').write("""# Zone review r0, zone 27

Two findings, both on 27/2: the sunken channels have no lines (medium, cartographer), and the steps into them are missing (low, decorator). 27/1 draws both.

What I am unsure of:

- **27/3, open ends at (1472, 768) and (1344, 1280).** The floor and the data end here, past the doors at (1408, 864) and (1408, 1184). The map leaves them open, cut off square, with no fade, arrow or name. They look like exits, but no data I have says where they lead, and the game map draws only a stub behind each door. No finding.
- **27/2, ladder at (438, 1024).** It climbs a shaft that ends in the dark. No map of this zone has floor above it, and the game map does not show this part. It may be an exit or a warp. No finding.
- **The ladder shafts between 27/2 and 27/3.** 27/2 draws a ladder at (586, 1024) and (1718, 1024); 27/3 draws the top of each as a hole, at (454, 1024) and (1594, 1024). The places agree. A hole reads as a way down only, though the ladder may go both ways. The style guide has no rule for the top of a ladder.
- **The channels in the rooms of 27/3**, at (899, 896) and (1149, 1152), are filled as pits. They are about 2 yalms deep and nobody walks in them, so I left them, though they are narrow channels too. Those of 27/2 and 27/1 on the upper level are drawn the same way.
- **The depth of the channels on 27/2** is about 1 yalm, right at the limit for a line. I raised it because 27/1 draws the same depth, and W-08 names sunken channels.
""")
