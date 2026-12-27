import json
C=["cartographer","reviewer"]
def h(i,t,b,f=C): return {"id":i,"for":f,"text":t,"applies_to":{"box":b}}
json.dump([
h("lava-is-no-floor","The flat orange squares are lava (mesh mag_camid), one sheet per 16 by 16 map units that runs on under the rock and past the cave walls. Its straight outer edges are no walls: cut the straight wall lines there, and take the cave's rim as the wall. The data counts the lava as reached floor; it lies below steep banks, so the trims mark it as not floor.",[160,160,384,368],["cartographer","decorator","reviewer"]),
h("canyon-outlines","The game map draws both canyons as closed long shapes. Their walkways end before the canyons do, so the preview has no line round the ends. The rim shows as a dark band in the main trim: north to south from v 176 to 304, west to east from u 225 to 352.",[176,176,192,304]),
h("canyon-outline-east","The same for the canyon that runs west to east, see canyon-outlines.",[225,241,352,256]),
h("upper-way-west-canyon","Two ways lie one over the other here. Upper, at 16 to 20 yalm: the caves at (172,212) and (192,200), the bridge at v 200, and the ledges south of it to v 229 on the west side and v 214 on the east side. Lower, at -4 to 2: the walkways on both sides, the bridges at v 232 and v 264. main shows the upper way, lower the one below.",[176,190,192,236]),
h("sloping-bridge","A sloping way climbs from the north walkway at about (270,247) to the ledge at (299 to 309, 253), 6 to 8 yalm high, and on into the cave at (300,256). The south walkway at -14 runs on under that ledge: see the lower trim.",[264,244,312,256]),
h("low-tunnel","A tunnel at -10 goes from the canyon at (317,255) south to a chamber at (313,280), under the corridors at +10. It is only in the lower trim; in main a corner of it looks out beside the corridor.",[303,254,320,287]),
h("high-tunnel","The tunnel from the bridge at v 200 climbs to about 50 yalm and ends over the north edge of the hall, from (200,214) to (231,219). The hall runs on under it: see the lower trim. It holds the way to Mount Zhayolm.",[197,197,232,221],["cartographer","decorator","reviewer"]),
h("lower-is-partial","Use the lower trim only in its four targets: F-6 and F-7, the north edge of the hall in G-7, the ledge in I-8 and J-8, and the low tunnel in J-9. Elsewhere its caves are cut open or missing, because the cut follows the nearest target floor; take those from main.",[173,190,326,290]),
h("hall-alcoves","The dark lobes beside the pools of three halls are the rock bed of the pools behind the wall, no floor and no way: here, and at (246,276), (249,299), (280,213), (281,236).",[194,243,222,253]),
h("lava-cavern","The great cavern and the boss hall south of it are in the data; the game map only hints at the cavern with loose lines and leaves the hall out. One causeway crosses the lava from v 286 to v 344. The rings are rock pillars cut through.",[306,272,384,368]),
h("removed-shelves","Rock shelves high on both canyon walls are cut away where they stand more than 2 yalm over the walkway. The game map does not draw them.",[176,188,340,290],["reviewer"])
],open('out/handoff.json','w'),indent=1)
