import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The way behind the northern rock in G-5 now reads as open, and nothing else changed. The map is right and reads well; only the straight darker edges where the beaches end are left, a low finding for compose."
d['remarks']={}; d['new']=[]
d['changes']=[
 {"id":"F006","status":"fixed","why":"The lines are now 6.1 px apart at the narrowest place, up from 3.9, and a clear strip of floor shows between the inks along the whole way."},
 {"id":"F005","status":"open","why":"Not changed: the straight darker edges at y 640, 768, 832 and 928 still show. It is low and for compose, so for the editors."}]
json.dump(d,open(p,'w'),indent=1); print(len(d['coverage']))
