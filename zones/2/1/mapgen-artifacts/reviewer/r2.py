import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','review-delta.json')
d=json.load(open(p,encoding='utf-8'))
d['summary']="Both water names now belong clearly to their water: Emfea Waterway stands beside the river, Newtpool has a leader into its pool. Nothing else on the map moved, nothing new was found, and no finding is left open."
d['new']=[]
d['changes']=[
{"id":"F004","status":"fixed","why":"Both names were settled through F005 and F006: one stands at its river, the other has a leader."},
{"id":"F005","status":"fixed","why":"The name is centred at (1350,885), 16 px from the shore line, clear of the bank below and between two grid lines. It reads as the name of the river."},
{"id":"F006","status":"fixed","why":"The leader ends on open water at (1000,1024), at the pool's north-east side, and crosses wall-18 and the shore only. The game map ends it farther south-west, but a line there would cross the tunnels or more walls (N-11). The pool has no room for the name itself, so a leader is right here (N-03)."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
