import json
p='out/review-delta.json';d=json.load(open(p))
d['coverage']['L-10']='unchanged, clean'
d['summary']='All seven findings of the last review are put right: the north chamber in G-6 is open, every cliff and terrace has its ledge, and the arrow in H-8 starts on the high side. One blemish is new: the two ways in G-6 run on with solid sides where the other tunnels have dashed ones.'
w={'F001':'both tunnels are open at full width up to the cut and run on; how their sides look is a new low finding',
'F002':'ledge-160 runs from the joint of the two ledges down to the wall; the change of tone now lies on a line',
'F003':'ledge-30 goes round the corner in one piece and runs out in the east',
'F004':'all six spots have their ledge, joined or ended at the plank and footbridges; the three added ones fit the heights too',
'F005':'water and edge end inside wall-47, nothing shows outside',
'F006':'ledge-161 joins ledge-79.1 to wall-89',
'F007':'the tail stands on the terrace strip, the arrow crosses only ledge-157 and its head lies in the tunnel'}
d['changes']=[{'id':k,'status':'fixed','why':v} for k,v in w.items()]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
