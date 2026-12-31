import json
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='bearclaw-signs':
        e['text']="F001, open with compose. In this run's round r0 the decorator's preview still draws no signs at the six ways to Bearclaw Pinnacle, and the five labels are untouched at their starting places, as E-12 asks. They lie over tunnels, red arrows and each other. z05c (1168, 959) shares the label of z058 and needs a sign of its own. If mapgen cannot make the signs, send the map back to the decorator with leave to place the labels by hand."
    if e['id']=='xarcabard-label':
        e['text']="F002: the label Xarcabard of exit z050 no longer shows in the decorator's preview. It is in the list removed of labels.json, and compose keeps it off now. That is right: the exit is on the surface, on map 5/0 (E-04, surface-exit-z050 of the cartographer). The finding can be closed if the finished map shows the same."
h=[e for e in h if e['id']!='way-out-tone']
h.append({"id":"way-out-tone","for":["cartographer","reviewer"],"applies_to":{"box":[872,1062,890,1104]},
"text":"The remark way-out-in-low-tunnel asks for the dark tone of the lowest tunnel on the way past exit z05a. In the decorator's preview that way is still pale: about #f1dcb0 at (880, 1085), nearly the same as the high tunnel at (870, 1104), #f2ddb2, while the low tunnel at (848, 1125) is #d5ae6a. The wall at (880, 1102) is closed, as asked. The decorator cannot change the tone; it comes from the drawing or from compose."})
json.dump(h,open('out/handoff.json','w'),indent=2)
open('out/report.md','w').write("""# Report of the decorator, 5/102 Uleguerand Range, round r0 of the regeneration

There were no remarks and no open findings for me, and this map has no game map. I checked the last decor against the floorplan as it is now, the texture maps and the drops in the data. decor.svg and labels.json are unchanged.

## On the map
- One-way arrows at the five steps of about 1.7 yalms: ledge-1 (1360, 699) south, ledge-2 (1061, 1104) west, ledge-3 (1104, 955) south, ledge-4 (1552, 987) south, ledge-5 (1349, 1360) west. Each still lies on its ledge and points the way the data gives.
- Xarcabard is off the map, and this time it stays off in my preview (F002). Its exit is on the surface, on map 5/0.

## Left out on purpose
- Water, stairs and landmarks: the pictures show none, only bare ice tunnels.
- The small ice flowers and icicles: too small for the map, and nobody finds the way by them.
- An arrow at the shaft at (1231, 654): it is a hole from the surface.
- Names of the caves: no source has any.

## Not solved
- **Bearclaw Pinnacle (F001).** Six ways lead there, so mapgen should draw signs (E-12), and I left the labels alone as told. My preview still has no signs: the five names lie over tunnels, arrows and each other. Like this the map is not fit to go out.
- **Way out in the west cave.** The editors' remark way-out-in-low-tunnel asks for the dark tone of the lowest tunnel north of (880, 1098). In my preview it is still as pale as the top tunnel. It is not mine to change; I handed it on.

## Unsure
- The five arrows have the smallest size allowed and still nearly fill the tunnels.
""")
