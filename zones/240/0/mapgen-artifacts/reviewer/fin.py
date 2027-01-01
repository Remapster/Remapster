import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The five islets and the lighthouse island have pale lines now, as the ticket asks; their shapes, places and labels are kept. All four exits can be reached, and the picture reads well from each of them. Only one low finding stays open, the shadow round gold buildings, which waits for the editors."
d['remarks']={"cartographer:islet-lines-half":"followed","decorator:ships":"followed"}
d['new']=[]
d['changes']=[
 {"id":"F010","status":"fixed","why":"all six outlines (wall-t8fd25, wall-td1238, wall-t38f47, wall-t89e15, wall-t9d735, wall-t1f6b6) carry data-unreached in the finished map and show pale in every picture; shapes and paper floor are kept"},
 {"id":"F014","status":"open","why":"the shadow is still there, and it is round more buildings than the finding names: Warehouse 1 and 2 (G-5, G-6) and the consulate (E-5, F-5, E-6, F-6) have it too, beside the Air Travel Agency and the Orastery. The third warehouse (C-6) and the stall (M-7) have none, so gold buildings are not treated alike. It waits for the editors' word"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']))
