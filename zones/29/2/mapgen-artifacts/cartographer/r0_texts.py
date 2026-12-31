import json,re
h=json.load(open('out/handoff.json'))
h=[e for e in h if e['id']!='hill-arc-wall']
for e in h:
    if e['id']=='zone-markers':
        e['for']=['decorator','reviewer','editor']
        e['text']="The exits to Monarch Linn (659,1040 on island-12) and Misareaux Coast (1674,1110 on island-6) were set by hand and are not exact (F007). The zone markers at 655,1097 and 1764,1105 lie in the open air. Both rims stay closed: the game map and the texture map show no opening or way on there."
    if e['id']=='south-lines':
        e['text']=e['text'].replace(" The ends at 1478,1399 and 1518,1398 stop at the cut."," In the south-east the coast (wall-17) runs out at 1604,1358 and the hill line (wall-22) at 1554,1342, as on the game map; what the data has beyond is the cut (southeast-lines-run-out).")
        assert 'runs out at 1604' in e['text']
h.append({"id":"hills-apart","for":["decorator","reviewer"],"text":"The hills wall-30, wall-31 and wall-32 are closed and stand apart from each other and from the southern heights, wall-22, with ways about 10 px wide between them, and two narrow gullies run into the heights at 1208,1235 and 1386,1267. This follows the remark central-land-hills-apart and the game map. In mg view --of zone grassy saddles join the hills at all three ways, so the 3D shapes alone would not show them. Keep the ways clear of stencils and labels.","applies_to":{"box":[925,935,1410,1280]}})
json.dump(h,open('out/handoff.json','w'),indent=1)
r=open('out/report.md').read()
r=re.sub(r'round r2\n\n.*\n','''round r0 of the regeneration

## Remarks

- **central-land-hills-apart**: done. wall-22 is now the southern heights alone. The northern hill (wall-30), the long hill (wall-31) and the hill at 1330,1022 (wall-32) are closed pale outlines. The three ways between them are open, 11 to 13 px from line to line at their narrowest. The gullies on I-9 and K-10 are drawn, down to 1208,1235 and 1386,1267. No floor is added, and all lines keep `data-unreached`.
- **southeast-lines-run-out**: done. The coast ends at 1604,1358 and the hill line at 1554,1342, both open and tapering. All that followed is gone.

The islands and the other lines are as they were.

## The drawing
''',r,count=1)
r=r.replace("- What the two zone markers in the open air mean; the brief lists no exits.","- The three ways: the game map draws them, but in the 3D view of the zone grassy saddles join the hills there. I followed the remark and the game map. Somebody who knows the zone's other map should confirm that people can walk through.\n- The two exits, to Monarch Linn and Misareaux Coast, are set by hand and not exact. I left both island rims closed, as no picture shows an opening.")
assert 'saddles' in r
open('out/report.md','w').write(r)
