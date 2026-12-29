import json
d={"format":"remapster-review-delta/1",
"summary":"The red arrow on the raised middle is gone and left no trace; ledges, ramps and floor are as before. The map now matches the zone's other terraces as the finding asks, and no new fault was found.",
"remarks":{},
"coverage":{
"G-8":"as before: tunnel on the floor's edge, open through door _3ln",
"H-8":"as before: north ramp open, its two loose ledge ends are where the drop runs out; chasm and sunken ledges unchanged",
"G-9":"as before: tunnel to 129/9 open and fading",
"H-9":"the arrow and its halo are gone, the ledge line below it is whole, the west ramp is open"},
"new":[],
"changes":[{"id":"F001","status":"fixed","why":"oneway.raised-middle is out of the map, with no halo left; the ledge and both ramps show that people walk up and down"}]}
json.dump(d,open('out/review-delta.json','w'),indent=1)
p='out/report.md'; s=open(p).read()
s=s.replace("No findings. All 9","The first review had no findings of its own. All 9").replace("Its ledges, the shadow at their foot and the arrow show the height.","Its ledges and the shadow at their foot show the height, now that the arrow is out (F001).")
s+="""
## After the zone review

Only the decorator ran. F001 is fixed: the red arrow on the raised middle is out, and nothing else changed. I first passed that arrow, as I judged this map alone. That maps 7, 10 and 15 have none is the zone reviewer's word; my folder does not show those maps.
"""
open(p,'w').write(s)
