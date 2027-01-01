import json
p='out/handoff.json'; h=json.load(open(p))
for e in h:
    if e['id']=='fountain-water':
        e['id']='fountain-dry'
        e['text']="The data has a water flag in the basin of the fountain, but the 3D view shows bare stone and the game map has no water colour there. The basin has the paper colour (F001)."
h.append({"id":"shut-gates-no-gate-lines","for":["reviewer"],"applies_to":{"box":[1136,920,1168,945]},
 "text":"The gates _282, _283 and _288 stand shut in the 3D view. The data I have does not say whether examining one opens it, so the cartographer's wall line stays (E-01) and I add no lines of R-03, no name and no arrow (ticket-2026-12-31). The same holds at (1152, 1424) and (803, 1258)."})
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
json.dump([{"id":"F001","reply":"fixed","text":"The basin has the paper colour inside. Its line stays, now in the plain decoration class in place of the water edge, as it is stone. The 3D view shows no water.","changed":["fountain.basin"]}],open('out/replies.json','w'),indent=2)
p='out/report.md'; t=open(p).read()
t=t.replace("There were no remarks and no findings.","""This run is for a regeneration ticket. The decor of 2026-12-27 stays, but for the basin of the fountain.

## Remark and finding
- ticket-2026-12-31: the cartographer has drawn a wall line at each of the three gates (_282, _283, _288). In the 3D view all three are shut. Nothing I have shows that a player opens one, so they get no gate lines of R-03. No decor, name or arrow lies behind them, so nothing of mine had to go.
- F001: fixed. The basin in Lion Square has the paper colour; its line is a plain decoration line.""")
t=t.replace("- Fountain of Lion Square, with water in its basin.","- Fountain of Lion Square, with a dry basin.")
t=t.replace("- Fountain: the data has water, the 3D view shows no clear surface.","- The three gates: the data does not say whether examining one opens it. If one does, it needs the two thin lines of R-03 in place of the wall line.")
open(p,'w').write(t)
