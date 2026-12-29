import json
p='out/review-delta.json'; d=json.load(open(p))
d["summary"]="The ways, tunnels and exits fit the data and the game map, and no wall closes a way. In the west the arrow to Talacca Cove ends beside the mouth of the way to Hazhalm Testing Grounds, so the two exits can be mixed up. The rest are blemishes: islet lines, two hills on the coast, the ruin's walls and one arrow's start."
f=lambda role,cell,box,ids,sev,cat,title,text:dict(role=role,cell=cell,box=box,ids=ids,severity=sev,category=cat,title=title,text=text)
d["new"]=[
f("decorator","D-9/b4",[430,1125,660,1325],["exit.zone_line:z27i","exit.zone_line:z27u"],"medium","readability","The Talacca Cove arrow ends at the way to Hazhalm Testing Grounds",
 "The arrow of z27i runs from 632,1138 to a tip at about 488,1190. That is some 35 px from the tail of the z27u arrow (521,1198) and 40 px from the open end of the way to Hazhalm Testing Grounds (528,1184). Its large head is the nearest one to that end, so the western way seems to lead to Talacca Cove, and the two arrows read as one bent line. Right is: each way's open end has only its own arrow beside it, and the tip of z27i ends well away from the end and the arrow of z27u, nearer to its own name. Change the angle or length of z27i, or move the names; both names may stay on the sea. Also in: D-10, E-9, B-9."),
f("decorator","I-6/a2",[1075,680,1135,765],["exit.zone_line:z276"],"low","correctness","The Arrapago Reef arrow starts above the bend, not at the way's end",
 "The covered way of z276 turns west at 1108,750 and fades out at about 1081,751. The arrow starts at 1100,738, above the bend. By E-05 it starts where the drawn road ends: move its tail to the open end, left of about 1080, and keep the tip under the name."),
f("decorator","K-7/c2",[1425,860,1450,890],["wall-47"],"low","design","A mountain and a hill touch the coast line",
 "The right foot of the mountain rm-mountain at x 1337, y 826.8 runs over the coast wall-47 into the sea at about 1440,880. The peak of the hill rm-hill at x 723.1, y 1061.9 (F-8/b4) touches the same coast at about 740,1065. Move the mountain some 8 px west and the hill some 8 px south, so that both stand on land clear of the line; wall-47 stays as it is. Also in: F-8."),
f("cartographer","D-1/a3",[126,120,1210,1020],["wall-66","wall-68","wall-69","wall-72","wall-73","wall-74","wall-75"],"low","design","Seven small islets have full ink beside pale ones",
 "S-02 gives islets that only the game map has lines of half their opacity. The decorator's islets have that, but these seven, about 25 to 55 px across, are as dark as the coast, though the pale islet-26 and islet-16 are about as large. So neighbours of one kind look different, such as wall-72 and islet-11. Put data-unreached=\"1\" on these seven lines. The large islands keep their full coast line (S-04). Also in: C-1, C-2, D-5, F-8, A-7, I-3."),
f("cartographer","E-10/a1",[612,1212,692,1244],["wall-18","wall-19","wall-20","wall-21","wall-22","wall-26"],"low","missing","Ruin walls as long as the drawn ones are left out",
 "The texture shows two more angled walls of the ruin, each about 9 by 10 px: one from 615,1222 by 624,1222 to 624,1232, one from 688,1231 by 679,1232 to 680,1241. They are as long as wall-19 and wall-26, which are drawn, so the ruin has gaps where the same wall stands. Draw these two like the others, as built walls. The pillars and the stub at 687,1251 may stay out."),
f("compose","E-10/b1",[626,1212,716,1262],["wall-18","wall-19","wall-20","wall-21","wall-22","wall-23","wall-24","wall-25","wall-26"],"low","design","Open ends of the ruin's walls are partly pointed, partly square",
 "W-10 has a wall that ends in the open taper to a point. Only wall-19 at 688,1216 and wall-22 at 634,1223 do so; the other open ends of the ruin, such as wall-18 at 663,1225 and wall-24 at 640,1258, are cut off square. Side by side the two kinds look like a mistake. Treat all open ends of these short walls alike."),
]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Review r0 of 79/1, Caedarva Mire

The map can be used: every way is open and all names of the game map are there. One medium finding goes to the decorator (the two western exit arrows); the others are low.

## Unsure

- **Hilltops.** The data counts the hills as floor and their slopes as walkable; the map leaves them out, as the game map does. I agree with it, but no picture here proves that players cannot get up. Someone who knows the zone should confirm it.
- **Walls on level ground.** In places, such as west of wall-7 in H-9 and in the pocket at 1200-1240, 1256-1318, only rows of trees close the ground off. I judged these by the trees and the game map, not by a barrier in the data.
- **Way west of the camp.** It ends with the data at 1328,1184 without a zone line. It fades out with no name; where it leads is not known from the files.
- **Coast.** It is traced by eye. Under the printed name of the Arrapago Islands it is a guess.
- **Islet lines.** S-02 (islets pale) and S-04 (coast full) both could hold for small islands. I asked for pale lines on the seven smallest only; the line between the two is my choice.
- **Tools.** The drops check lists 6112 drops with no line. Those I looked at are on the hills left out or beside a drawn bank. I did not go through the whole list.
""")
