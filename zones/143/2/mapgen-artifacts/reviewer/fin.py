import json
p='out/review-delta.json';d=json.load(open(p))
d['summary']="The map is clear and close to the game map: tunnels, hall, ring, mill and water are all there and at their true places. One tunnel in J-6 is drawn open where a heap of boulders closes it, in the data and on the game map. Besides that there are only two small seams in the floor's tone."
d['coverage']["I-7"]="ring solid over the lower floor, whose shore is dashed under it; mill at its true place; the passage south is a real brick tunnel over the channel (3D), so its strip is right. Doors _3z8, _3z9 and _3za are 0.1 yalm points at the mill, in no wall. The 7.7 yalm drop is the grating nobody reaches. Two seams in the tone (findings)"
d['coverage']["I-8"]="west chamber clean. The two loose ends at y 970 are the channel's sides running into the rock and taper as they should; nothing is drawn at the lift, which has no floor of this map round it"
d['coverage']["J-8"]="side pocket, crossing and east chamber follow the texture and the game map, no gaps"
d['new']=d['new'][:1]+[
{"role":"compose","cell":"I-7/b3","box":[1110,890,1128,904],"ids":["floor-8","floor-5"],"severity":"low","category":"design","title":"A seam where the passage south begins",
"text":"At y 896 the light tone of the gallery (floor-5, about 32 yalm) stops in a straight line, and the strip of the passage (floor-8) goes on in the darker tone of the low ground, though the way stays level there. E-02 asks for a floor that goes on without a seam. Right: the strip has the height tone of the floor it goes on from."},
{"role":"compose","cell":"I-7/a1","box":[1098,828,1144,860],"ids":["floor-5"],"severity":"low","category":"design","title":"A straight-edged patch of tone on the ring",
"text":"On the west side of the ring the darker tone of its northern half ends in an upright straight edge at about x 1101, y 838 to 855, with a cut corner below it, lengthwise in the way; a smaller corner of it shows on the east side near 1139,844. The ring climbs along its length, from about 27 to 31 yalm, so H-02 asks for a change of shade across the way. Right: the edge between the two shades runs from wall to wall across the ring."}]
json.dump(d,open(p,'w'),indent=1)
open('out/report.md','w').write("""# Review r0, map 143/2 (Palborough Mines)

One finding for the cartographer (medium), two for compose (low).

What I am unsure of:

- **Narrow spot in J-6 (1246,776).** The game map closes the tunnel, and a heap of boulders nearly 3 yalm high lies across it. The easiest way over has steps of 1.2 to 1.3 yalm, only just above the climb of 1.0 in the brief. I sampled the heights on a grid of 1 px, so a somewhat gentler way could be hidden between the points. Somebody who can walk there in the game would settle it.
- **Narrow spot in J-7 (1313,840).** The game map closes this one too, but over its rocks the floor climbs at most 0.9 yalm at a time. I left it open. I did not measure the room between the rocks and the roof of the tunnel. If people cannot pass here, it should be closed like the other.
- **Chambers behind the passages to map 1.** The game map of this map draws them. E-02 says to draw the way past a passage as far as the game map does; Z-02 says only a strip is on both maps, and its picture shows a hall on both as wrong. I followed Z-02 and raised nothing.
- **Gallery's inner edge.** Whether people can jump down to the lower floor, which would ask for a red arrow (E-09), is not in the data.
- **East bank of the channel.** Whether people can wade to it is not in the data. It is drawn at full strength, as on the game map.
- **South end of the channel.** The water ends at y 970 in a straight edge, where the game map lets it fade. No rule asks for a fade, so this is no finding.
""")
