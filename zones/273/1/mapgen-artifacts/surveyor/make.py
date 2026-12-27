import json
R="roofs of the tunnels people reach: "
reach=[([166,158,251.8,250.3],"north-west loop and the maze"),([157.3,229,166,250.3],"west side of the maze"),([146.3,238,157.3,250.3],"west side of the maze"),
([140.7,250.3,221,292],"south half of the maze"),([251.8,184.5,254.5,188],"bend under the closed north shaft"),([249.5,187,284,258],"great cave to the middle hall"),
([284,210,298,258],"middle hall, west part and the way south"),([297,221.7,310,226],"middle hall, neck"),([309.6,158,372,232],"way to Morimar Basalt Fields"),
([221,250,313.5,338],"cave and ways south of the middle hall"),([240.5,338,345,370],"way to the pit"),([215,366,326.8,440],"south caves")]
U="roof of a closed way the game map draws, floor "
un={"north arm to Kamihr Drifts":[([266,112,282,121.5],42.5),([282,112,292,127.5],36.3),([279,127.5,292,130.5],33),([282,130.5,292,140],28),([275.5,130.5,282,140],24),([265,130.5,275.5,140],18.8),
 ([265,140,281,155],13.5),([281,145,292,157.5],8),([282.5,157.5,298.5,171.2],3.5),([298.5,162,310,172],-1),([282.5,171.2,298.5,218],-6.5),([298.5,172,310,221.7],-6.5)],
"north cross way":[([275.5,162,282.5,172.5],-7.5),([264,162,275.5,169.5],-10),([262,169.5,275.5,173],-12.5),([262,173,280,190],-16.5)],
"north shaft":[([249,140,262,188],-16.5)],
"east arm to Yorcia Weald":[([298,226,352,274],-7),([331,274,340,284],-3),([340,274,344.5,287],2.5),([344.5,275,356,284.5],6.8),([346,284.5,356,288.5],12),([346,288.5,355,300],15.7),([355,288.5,357,300],19),([357,290,372,306],22.5)],
"west chamber and its way":[([108,226,148,264],-26.5),([140,226,149,237.2],-32.5),([149,226,157.3,237.2],-36.5),([154,212,166,229],-36.5)],
"way to Cirdas Caverns":[([313.5,288,324,300.5],-31.5),([313.5,300.5,324,306.6],-35.5),([313.5,306.6,325,316],-42.3),([325,306,340,320],-46)],
"way to Marjami Ravine":[([217,318,221,333],-21.5),([213,320,217,334],-16.5),([209,322,213,333],-13.7),([202,326,209,333],-11.5),([202,333,213,344],-7.5)],
"west end of the Marjami side cave":[([224,336,240.5,352],-25.5)],
"south-east end":[([326.8,416,342,427],-24.5),([329,427,342,429],-22),([329,429,346,444],-17.3)]}
ops=[{"op":"cut","above":3,"box":b,"why":R+w} for b,w in reach]
ops+=[{"op":"cut","h":h,"box":b,"why":"roof of a way nobody reaches that the game map draws: "+k} for k,l in un.items() for b,h in l]
json.dump({"format":"remapster-trim/2","trims":[{"name":"tunnels","why":"all tunnels and caves, the ones people reach and the closed ones the game map draws; roofs taken away","target":[{"source":"main"}],"ops":ops}]},open('out/trim.json','w'),indent=1)
print(len(ops))
