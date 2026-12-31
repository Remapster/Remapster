import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The west cave with Maison de Beaulaurand is on the map, with its way north to the river, its way east through the gate and its closed dead end south, and it matches the heights and the game map. The four hollows with water are green ponds, only the abbey's ditch is still brown. Every way can be walked. Left are two low findings that no role of this loop can fix: the river's west end for compose and the editors' question on Devil's Finger."
d['remarks']={"cartographer:hollows-with-water":"followed: wall-66 to wall-69 are closed lines without a pit mark and without floor inside, each filled with the pond colour; the three pits of the abbey's ditch stay brown"}
d['changes']=[
{"id":"F010","status":"fixed","why":"seen at zoom 16, wall-54, wall-48, wall-49 and wall-50 each end inside the shore wall and nothing shows on the land side"},
{"id":"F009","status":"open","why":"better in part: the north end at x 960 now fades out between two tapered banks, as the south end does. The west end is as before: the water stops at full colour in a straight edge at x 532, and the shore wall-t4a2e4 ends round and at full width at (532, 926). S-05 now has the rule: the banks stop apart and the water fades out. The game map lets the river fade there"},
{"id":"F002","status":"open","why":"nothing changed at the pillar; it still waits for the editors' word on the tongue of land"}]
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
print(len(d['coverage']))
