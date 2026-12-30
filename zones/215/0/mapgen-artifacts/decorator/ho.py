import json
h=json.load(open('out/handoff.json')); R=['reviewer']
def e(i,b,t,f=R): return {"applies_to":{"box":b},"for":f,"id":i,"text":t}
h=[x for x in h if x['id'] not in('tor-cliffs-recut','tor-lowest-ledge-open','ways-cut-to-composed-walls','narrow-way-1420-1196')]
h+=[{"for":R,"id":"ways-cut-to-composed-walls","text":"ways-west and ways-east run up to the edge of the wall lines as compose draws them, which differs a little from drawing.svg. So decor-check says the fill lies on walls; on the composed map it does not cover them. In this run ways-east changed only at the foot of the Tor, within 5 px of it; ways-west did not change."},
e("tor-cliffs-recut",[1250,1023,1386,1181],"cliff-faces and cliff-1 to cliff-6 were made anew from the cartographer's floor on quarter px (remark tor-fine-lines). The rock colour fills what lies between the floors and the ground, with the floor's own corners. The lines are 0.4 px wide, 0.5 before, and lie on the rock side of each edge. Where the rock is narrower than about 1.1 px, one line runs along its middle in place of two that would merge into a thick one: so one line there stands for the top and the foot of that cliff. The line shapes are outlines filled with ink, as no class is that thin, so their own points are finer than quarter px."),
e("tor-ledge-407-line",[1296,1033,1301,1036],"floor-407 touches the ground here with no rock between, but the heights drop from about -8 to -18 within one or two of their pixels. It got a cliff line along that edge."),
e("tor-open-edges",[1254,1092,1374,1181],"No line stands where a ledge meets the ground on a slope: the two ways up of the remark tor-lowest-ledge near (1371,1097) and (1367,1107), and three more like them near (1257,1139), (1325,1175) and (1335,1179). Beside the first way up, from (1370,1095) to (1371,1098), and at the west end of the last place, near (1334,1178), the heights also show a lip of about 2 yalm inside or along the floor. No line was drawn on it, as the ground runs on beside it. None of these was walked in this zone."),
e("tor-slits-plain",[1270,1046,1352,1160],"Two slits in the floor of the top, (1347,1047)-(1352,1048) and (1271,1155)-(1272,1159), have no line and no rock colour. The heights rise there by about 1 to 1.7 yalm in even small steps, a slope and no cliff."),
e("tor-shaft-line",[1306,1100,1317,1108],"floor-460, the bottom of the shaft, has its cliff line all round. The floor has the same light colour as the top, some 14 yalm higher, so only the line and the cracks beside it show that it is deep."),
e("small-faults-outside-tor",[1226,1188,1428,1227],"Outside the Tor nothing was changed, as tor-fine-lines asks. Seen there: the edge of gas-12 lies on the wall wall-712 for about 8 px near (1232,1219); and the way near (1420,1195), between wall-518 and the hill south of it, is so narrow that svgq reach calls it closed, though the texture shows open ground.",["cartographer","reviewer"])]
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write('''# Abyssea - Attohwa, map 215/0, decorator, round r0

This run is about Parradamo Tor (remark tor-fine-lines). Changed in `decor.svg`: `cliff-faces`, `cliff-1` to `cliff-6`, and `ways-east` at the foot of the Tor. Everything else, `labels.json` too, is as it was.

## The remarks

- **tor-fine-lines**: rock faces and cliff lines were made anew from the cartographer's floor on quarter px. The lines are 0.4 px wide, 0.5 before, and turn only where the floor turns. Where the rock is narrower than about 1.1 px, one line runs along its middle, as two would merge into a thick one.
- **tor-cliff-lines**: no nook was smoothed away and no ledge widened. The lines lie on the rock, not on the ledges; only in the narrowest rock do they reach over the edge, by less than 0.25 px.
- **tor-lowest-ledge**: both ways up are open, and the ledge runs on round the bay with no line across it.
- **tor-ledges-apart, tor-cliff-tone**: the ledges are light, the ground dark, the rock colour is the same as before.
- **tor-no-route, tor-no-arrows**: none is drawn on the Tor.
- **ways-darker**: `ways-east` meets the new foot of the Tor with no gap. It reads well in the Abyssea colours.
- **whole-zone**: the shapes on the Tor were cut from this map's floor. The plains, gas marks and leaders were left as they are.
- **gas-blocked, miasmas**: the 16 marks were not touched; nothing is drawn at the 22 miasmas.
- **pages-not-to-open**: none was opened.

## Unsure

- Nobody has walked the Tor in this zone. The lines follow the heights and the cartographer's floor.
- Beside the way up near (1371, 1097) the heights show a lip of about 2 yalm. It has no line, as the slope runs on next to it.
- Three more places look like slopes from the ground onto a ledge: near (1257, 1139), (1325, 1175) and (1335, 1179). They have no line.
- At (1253, 1131) a tip of floor under 1 px wide leaves a tiny ring in the line, seen only at a very high zoom.
- The bottom of the shaft in the middle of the top has the colour of the top; only its line sets it apart.
- As before: whether people reach the tunnel north of ledge-4 by warp. Its one-way arrow stays.

Small faults outside the Tor are in the handoff, not changed.
''')
