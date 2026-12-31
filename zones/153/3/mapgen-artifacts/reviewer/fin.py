import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is in good shape. The new wall at the stream, the ledge between the halls, the bare cliff top and the two small red arrows are all in as asked, and the high north-east tunnels now have their lighter tone. All that is left is a faint tone blemish for compose."
d['remarks']={k:'followed' for k in ["cartographer:hall-step-ledge","cartographer:stream-shelf-wall","cartographer:cliff-top-bare","decorator:two-more-one-way-drops"]}
d['new']=[{"role":"compose","cell":"I-8/b1","box":[1108,966,1140,1001],"ids":["tone.L0.b1","floor-1"],"severity":"low","category":"correctness",
"title":"Thin pale slivers along the wall where the tone changes",
"text":"At the bend where the climb goes over to the lighter tone, a strip of the lighter tone about 1 px wide shows between the darker ground and the wall, from about 1108,970 to 1138,980. A pale fleck about 5 px long lies at the inner corner, at about 1131,998. It looks as if the tone follows the wall's plain line and not its uneven one. The tone should run evenly up to the wall (F-01, H-02). It is only seen zoomed in."}]
d['changes']=[
{"id":"F003","status":"fixed","why":"The tunnels in J-7, J-8 and J-9 are clearly lighter than the chambers now, and the climb in I-8 changes tone along its length."},
{"id":"F004","status":"fixed","why":"The shelf behind ledge-8 is gone, and with it the sliver: at 900,784 there is bare paper behind wall-28 and nothing else."},
{"id":"F008","status":"fixed","why":"wall-28 runs as one wall along the old line of ledge-8 from 911,770 to 902,813, meets both walls, and has bare paper behind it."}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
