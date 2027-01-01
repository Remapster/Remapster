import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The arena reads at once: a grass disc in a dark pit with free rock pillars, and steps east into a closed cave. The pale terrace, clefts and north cave are rightly shown as out of reach, and nothing suggests a way out. Only the drops inside the two side clefts of the terrace lack their lines."
d['remarks']={"decorator:wood-round-the-arena":"followed"}
d['new']=[{"role":"cartographer","cell":"F-9/b2","box":[738,832,784,1160],"ids":["floor-3"],"severity":"low","category":"missing",
"title":"Drops inside the two side clefts of the west terrace have no line",
"text":"The clefts north and south of the terrace look like one flat floor each, but heightmap.arena has sharp drops across them (W-05). South cleft, F-9: the grass shelf in the northwest (8 yalms) stands about 3 yalms above the bottom (5 yalms), with its edge from about (776,1101) by (764,1110), (760,1122) and (758,1136) to (743,1136); and the ground rises again by 2 to 3 yalms along y 1157, from (749,1157) to (775,1157). North cleft, F-7: a shelf of 8 yalms ends 3.5 to 4 yalms above the bottom (4 yalms) along (751,938), (762,935), (762,912), (776,912); and the west side (11.5 yalms) stands about 3 yalms above that shelf, from about (760,832) by (757,890) to (748,906). Right would be a ledge along each of these edges, ending on wall-10, pale like the other ledges there (data-unreached). Nobody was found to reach the clefts, so it misleads nobody. Also in: F-7."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
