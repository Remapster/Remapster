import json
rim=[456,520,1592,1528]; W=[748,1064,900,1216]; E=[1132,680,1284,832]; dr=["decorator","reviewer"]
h=[
dict(id="rim-closed",**{"for":dr},text="The rim is closed all round on purpose. The way to Al'Taieu is a spot inside the west ruin, (824, 1140), not an opening in the rim, so the floor is one island for svgq reach.",applies_to={"box":rim},meant=True),
dict(id="rim-smoothed",**{"for":dr},text="The rim follows the visible ground of the texturemap and heightmap; tufts and notches narrower than about 3 yalms are cut off. Unseen walls stop people inside it, before the visible edge. They have no line of their own: a second line close inside the rim would only confuse. No drop leads down here.",applies_to={"box":rim}),
dict(id="west-ruin-dais",**{"for":dr},text="The light square is the stone dais of the ruin, about 1 yalm high in three low steps, climbed from every side: no ledge. For the decorator: the steps run round all four sides (squares of about 92, 76 and 62 px, middle 824, 1140), and four pillars stand on bases of about 16 px, 1 yalm high, at (824, 1087), (771, 1140), (878, 1140) and (824, 1194). The pillars have no wall line, as they are posts, and need a landmark. The worn paving beyond the dais breaks up into earth and is drawn as natural ground.",applies_to={"box":W}),
dict(id="east-ruin-walls",**{"for":dr},text="The light square is the dais, half a yalm high in two low steps. The four short diagonal lines are the ruin's broken walls and end in the open on purpose. For the decorator: a pillar of about 9 px, set as a diamond, stands at the inner end of each: (1181, 729), (1235, 729), (1181, 781), (1235, 781). The worn paving beyond the dais is drawn as natural ground.",applies_to={"box":E}),
dict(id="lone-wall",**{"for":dr},text="A broken wall, about 5 yalms long, stands alone here; it is drawn, though short, because the open ground has few things to find one's way by. Both ends are free on purpose. For the decorator: a pillar stands at its north end (748, 716), and a single one at (824, 680).",applies_to={"box":[736,668,832,780]}),
]
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
open('out/report.md','w').write("""# Apollyon, map 38/102, round r0

No feedback and no findings were open. There is no game map and no traced line for this map, so every line is drawn by hand from the texturemap and heightmap.

## Drawn
- The platform: one floor of natural ground with one closed natural rim.
- The two ruins: their daises as laid floor, and the four broken diagonal walls of the eastern one.
- The lone broken wall in the north-west.

## Left out on purpose
- Tufts and notches of the rim narrower than about 3 yalms.
- The unseen walls just inside the rim, and the face in E-11: the rim is enough there.
- Lines round the daises: their steps are low and people walk up them.
- The pillars: they are posts, left to the decorator with their places in the handoff.
- The tops of the ruins, which are no floor.

## Unsure
- The paving round both daises runs on, ragged, into the earth. Only the daises are drawn as laid floor; an outline that followed the paving looked like a splash in the preview.
- The lone wall is short enough to leave out under W-08. It is kept as something to find one's way by.
- The place of the way to Al'Taieu is set by hand in the data. If it is not inside the west ruin, the rim may need another look.
""")
