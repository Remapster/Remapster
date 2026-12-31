import json
p='out/handoff.json';h=json.load(open(p))
i=[e['id'] for e in h].index('west-hollow-ledges')
h[i]={"applies_to":{"box":[760,1108,812,1160]},"for":["surveyor","decorator","reviewer"],"id":"west-hollow-pit-drawn","text":"The hollow in the west of the hall is a pit now (wall-1, data-pit), as the remark west-hollow-pit asks: nobody gets in or out. The game map shows plain floor there; the difference is meant. The two ledges and the way in at (806,1124) are gone. This replaces the earlier handoffs west-hollow-ledges and west-hollow. It needs no arrow. The pit takes the place of the hall's wall in the west: the wall ends on it at (770,1114) and (794,1142)."}
for e in h:
    if e['id']=='pits':
        e['text']=e['text'].replace("The three dark shapes","The three dark shapes in the middle and east of the hall").replace("which the brief says players reach; it leads nowhere","and an unseen wall runs round each; the plate leads nowhere")
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False);open(p,'a').write("\n")
open('out/report.md','w').write("""# Cartographer, 205/17, round r0

Regeneration run with one new remark and no findings. The rest of the drawing is as the last run left it.

## Remarks
- west-hollow-pit: done. The hollow at F-9 is one closed wall line with data-pit="1" (wall-1), on the points the remark names, and the hall floor ends at it. The point (763,1128) of the old west wall is kept between (762,1135) and (770,1118). ledge-1 and ledge-2 are gone, with the short end to (810,1129). The wall of the hall ends on the pit at (770,1114) and (794,1142); the stretch of it along the west of the pit is now the pit's own line. My handoff west-hollow-ledges is replaced by west-hollow-pit-drawn.

## Checked
- Preview of the whole map, and the hall beside the game map: the pit is filled like the other three.
- lint and reach are clean. doors names the same three doors as the handoff open-gates explains.

## Left out on purpose, as before
- The tunnel past the zone line that bends west to x 192, and its traced line wall-tad343. The game map ends the way going south.
- The rock knobs in the north and east pits.
- Lines at small steps and steep rock along the tunnel walls. The game map has none there.

## Unsure
- The unseen wall at the hollow (stops.geojson) runs up to about 20 px further into the hall than the pit's edge, from about (798,1099) over (829,1120) to (822,1128). The strip between is drawn as floor, as the remark says, though people may be stopped before the edge.
- The shelf along the walls of the bend at I-9 to J-10 is partly wider than 10 px, so W-05 of 2026-12-30 may ask for a ledge there. I left it as it was: the game map has no line, and the last review had no finding on it.
- That nobody can walk past the zone line z5p6. The simulated walker does go on there; it knows no exits.
""")
