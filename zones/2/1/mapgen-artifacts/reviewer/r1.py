import json,os
p=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','out','review-delta.json')
d=json.load(open(p,encoding='utf-8'))
d['summary']="The river to 2/2 now runs on north-west as on the game map, and the tip of island-south is closed. Nothing new was found and nothing else moved. Only the place of the two water names is left, a question for the editors."
d['new']=[]
d['changes']=[
{"id":"F001","status":"fixed","why":"water.river runs on north-west and fades at about y 476. Both shores have their line, meet floor-8 and wall-9 without a gap and fade with the water. It lies some 40 px east of the game map's river, as the data has it (M-03)."},
{"id":"F002","status":"fixed","why":"wall-32 closes in a rounded tip at (1467,1319) and floor-12 runs up to it; the river beside it is unchanged."},
{"id":"F003","status":"accepted","why":"The rock in its own size is 28 by 20 px, the islets about 15 px wide, so it would hide their outlines. The finding allowed for that; the outlines show the islets."},
{"id":"F004","status":"open","why":"Both names stand where they did, without a leader. It is for the editors. The cell given was wrong: Newtpool stands in E-7, Emfea Waterway in L-7 and M-7; the box is right."}]
json.dump(d,open(p,'w',encoding='utf-8'),indent=1,ensure_ascii=False)
