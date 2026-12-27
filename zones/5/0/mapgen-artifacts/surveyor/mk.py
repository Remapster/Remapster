import json
M=lambda box,h=None:({"source":"main","box":box,"h":h} if h else {"source":"main","box":box})
T=[M([256,153,276,190],[60,110]),M([276,153,318.5,190],[60,98.9]),M([318.5,158,326,170],[60,90]),M([318.5,170,326,190]),M([326,158,352,191]),
M([337,200,379,249],[0,33]),M([349,201,366,222],[0,50]),M([337,218,343,226],[0,50]),M([379,238,392,250]),M([362,268,376,288]),
M([322,270,343,284],[-51,-10]),M([322,284,343,316.5],[-51,-22]),M([336.5,312,343,342],[-51,-14]),M([331,337,343,342],[-51,-5]),
M([253,337,285,350]),M([170,276,200,310],[0,60]),M([194,378.5,198,387]),M([257,226,278,254]),M([246,263,268,279]),
M([218,176,229,183],[140,180]),M([229,176,246,191])]
trees=lambda:{"op":"drop","names":["_gar_w13_h"],"why":"the conifers of the lowest field: their crowns hide the floor under them"}
d={"format":"remapster-trim/2","trims":[
{"name":"surface","why":"the open snow fields, as the game map draws them","target":[{"source":"main"}],"exclude":T,"ops":[trees()]},
{"name":"tunnels","why":"the ice tunnels: under the fields, and through the rock from one field to the next; the game map draws only their mouths","target":T,
"ops":[{"op":"cut","above":3,"why":"the snow fields, rock and tunnel ceilings over the tunnels"}]}]}

C=lambda t,why:[{"op":"cut","box":b,"h":h,"why":why} for b,h in t]
deep=[([174,257,232,284],30),([192,284,232,303],30),([186,257,201,262.5],4),([186,262.5,191,269.5],12),([185.5,269.5,191,278],20),([182,274,185.5,278],26),([202,294.5,206,297],26),
 ([210,274,214.5,286],4),([214.5,274,222.5,278.5],12),([217,270,222.5,274],20),([210,286,214.5,294.5],12),([202,290,210,294.5],20)]
mid=[([168,256,232,318],57),([182,270,191,287],44),([186,266,194,270],48),([194,266,206,270],44),([202,270,206,278],52),([198,282,202,286],52),
 ([202,282,206,290],44),([194,290,210.5,294.5],42),([210.5,290,222.5,309],35),([168,257,182,280],35)]
up=[([168,256,232,318],104),([186,257,191.5,264.5],98),([191.5,257,196,261],92),([196,257,200,261],88),([194,261,198.5,270],72),([200,257,206,261],82),([198.5,261,210,270],78),
 ([210,261,214,274],84),([202,274,218,278],84),([202,278,206,287],76),([218,274,222.5,290.5],91),([214,282,218,286],94),([210,282,214,288],98),([222.5,290,230,294],84),([218,290.5,222.5,294],88)]
out=C([([0,0,512,256],-90),([0,256,168,512],-90),([232,256,512,512],-90),([168,318,232,512],-90)],"the map outside the ridge, which other trims show: this one is for the closed tunnels only")
roof="the ridge, the falls and the tunnel's own ceiling, cut between its floor and its ceiling here"
foot=[{"source":"main","level":0,"box":[200,310,216,316],"h":[10,40]}]
d["trims"][1]["ops"]+=C(deep,roof+": the lowest storey of the tunnels behind Thousandfall Ridge")
d["trims"]+=[{"name":"ridge-middle","why":"the middle storey of the tunnels inside Thousandfall Ridge; the data counts them as unreached, so the target is only the field at the foot of the falls, where they come out","target":foot,"ops":C(mid,roof)+out},
{"name":"ridge-upper","why":"the upper storey of the tunnels inside Thousandfall Ridge; unreached in the data too, so the target is the same field at the foot of the falls","target":foot,"ops":C(up,roof)+out}]
low="roofs of the tunnels of the storeys below, which other trims show open"
for t,b,h in((2,[184,256,232,290],[-20,29]),(2,[168,286.3,192,310],[0,60]),(2,[202,294.5,208,307],[0,44]),(3,[172,256,232,301],[-20,57]),(3,[190,270,201.8,287],[40,72])): d["trims"][t]["ops"]+=[{"op":"drop","box":b,"h":h,"why":low}]
link=[([273.5,238.5,280,250],204),([280,238.5,283.5,247],209),([283.5,238.5,286.5,247],216),([286.5,240,289.5,247],221),([289.5,238,298,247],228),([287,232,298,238],235),
 ([273.5,250,279,257],199),([270,256,286.5,263],198),([265,256,270,266.5],192),([265,266.5,272,270],186),([265,270,272,275],181),
 ([286.5,247,298,275],170),([279,247,286.5,256],170),([272,263,286.5,275],170)]
o=d["trims"][1]["ops"]; g=o.pop(0)
o[:0]=[dict(g,box=b) for b in ([0,0,287,238.5],[287,0,512,232],[298,232,512,512],[0,238.5,273.5,256],[0,256,265,512],[265,275,298,512])]
o+=C(link,"the rock and the tunnel ceiling over the tunnel from Bearclaw Pinnacle south to H-9 and east to its exit z05c: it climbs away from the reached floor, so the cut over that floor would take it away")
d["trims"][0]["tracing"]={"city_shortest_line_yalm":8}
json.dump(d,open('out/trim.json','w'),indent=1)
