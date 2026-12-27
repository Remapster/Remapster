import json
p='scratch/draw.py';s=open(p).read()
def r(s,a,b):
    assert s.count(a)==1,a; return s.replace(a,b)
s=r(s,"\nu=' data-unreached","\nline('567,1022 576,1024 585,1024',id='wall-23')\nu=' data-unreached")
s=r(s,"line('805,1153 832,1153',cls='wall_built',id='wall-t9acb8')","line('805,1153 832,1153',cls='wall_built',id='wall-t9acb8')\nline('754,1153 783,1153',cls='wall_built',id='wall-24')")
open(p,'w').write(s)
p='scratch/ho.py';s=open(p).read()
s=r(s,"It is drawn with paler lines (F-03).","A rope fence stands before the stair, so the rock line of the clearing runs across the mouth (wall-23) and the tunnel behind has paler lines (F-03).")
s=r(s,"The short built line is the east half of the Village Gate's palisade, as on the game map. The way through is open west of it.\",[800,1148,836,1158]","The two built lines are the Village Gate's palisade; the gateway between them, x 783 to 805, is open. The game map draws only the east one. The west one runs from the rock to the gate post, partly under the lookout.\",[750,1148,836,1158]")
s=r(s,"# Kazham, round r0: walls and floors\n\nNo remarks and no findings were open.\n","# Kazham, round r1: walls and floors\n\nNo remarks were open. Two findings, both fixed:\n- F001: the rock line of the auction clearing now runs across the mouth of the closed tunnel (wall-23). The paler tunnel behind it stays.\n- F003: the west half of the Village Gate's palisade is drawn (wall-24), with the gateway open from x 783 to 805.\n\nNothing else changed.\n")
s=r(s,"The Village Gate keeps the short stroke of the game map.","The palisade of the Village Gate is drawn.")
s=r(s,"- The closed tunnel south of the auction: the game map leaves it out, F-03 draws it with paler lines. I drew it.\n","")
s+='''
json.dump([{"id":"F001","reply":"fixed","text":"The 3D view shows the rope fence and the roots. A natural wall line now closes the mouth from 567,1022 to 585,1024, joined to the lines on both sides. The stub's floor and the paler tunnel stay.","changed":["wall-23"]},
{"id":"F003","reply":"fixed","text":"The 3D view shows the palisade west of the gateway. A built line now runs from the rock wall at 754,1153 to the west post at 783,1153. The gateway stays open from 783 to 805.","changed":["wall-24"]}],open('out/replies.json','w'),indent=1)
'''
open(p,'w').write(s)
