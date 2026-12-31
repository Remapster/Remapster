import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The halls, tunnels, door _1v0, the three ledges and the exit to Bhaflau Thickets follow the data and read well. Both ways south now end at the shut gates at y 1136, and nothing is drawn behind them. No new finding."
d['remarks']={"cartographer:no-torn-arena":"followed"}
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"The torn arena is left out, as the remark no-torn-arena asks; nothing is drawn there any more."},
{"id":"F002","status":"fixed","why":"The broken west tunnel is left out, as the remark no-torn-arena asks; the way ends at wall-6, the shut gate."}]
json.dump(d,open(p,'w'),indent=1)
