s=open('scratch/lab.py').read().split('\n'); o=[]
for l in s:
    if "z3i2'," in l: l="ex('exit.zone_line:z3i2',54,84,180.0,[-78,-130],'center','middle',260,'Label moved above its arrow: west of the arrow it would cross the coast')"
    if "z3i4'," in l: l="ex('exit.zone_line:z3i4',108,84,180.0,[-152,90],'center','middle',200,'Label moved under its arrow, in three lines: west of the arrow it would cross the coast, and no free land here is wide enough for two lines')"
    if "place.delkfutts" in l: l="""{'id':'place.delkfutts-tower','type':'building','anchor':{'map':[731,768]},'label':{'text':"Delkfutt's Tower",'offset':[-71,-236],'align':'center','valign':'middle','wrap':200},'leader':{'points':[[0,-43]],'shape':'straight','start':'none'},'note':"gamemap: printed at (576, 642); the cave this map adds lies there, so it stands north of the cave with a leader to the tower"},"""
    o.append(l)
open('scratch/lab.py','w').write('\n'.join(o))
