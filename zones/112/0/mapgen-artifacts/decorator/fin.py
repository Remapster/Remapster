import json
p='out/labels.json'; d=json.load(open(p,encoding='utf-8'))
l=d['labels'][-1]; l['anchor']['map']=[1311,1183]; l['label']['offset']=[-13,-41]
l['note']="brief: table of exits, Dynamis - Xarcabard (135) at (1322, 1178), set by hand; the game map prints no name here (N-02, F012). Anchor about 12 px west of it, in the middle of the road, clear of both walls"
open(p,'w',encoding='utf-8').write(json.dumps(d,indent=2,ensure_ascii=False)+'\n')
