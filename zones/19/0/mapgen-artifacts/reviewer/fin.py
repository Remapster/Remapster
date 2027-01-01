import json
p='out/review-delta.json'; d=json.load(open(p))
d['summary']="The map is clean and easy to read: one island of two chambers with a neck between them, a raised gate platform with steps at each end, one named exit in the north and a closed bridge in the south. Rim, platforms, pillars and steps match the height and texture pictures. Nothing to send back; two questions for the editors are in the report."
c=d['coverage']
c['H-6']+="; the gate's reached floor fills nearly the whole width between the pillars, so the wide opening is right"
c['H-10']="gate open from pillar to pillar: the reached floor runs there from x 980 to 1064, wider than door _0j0 (57 px), and the 3D view shows only branches at the sides; a door needs no symbol (R-03)"
c['G-7']+="; the strip along the rim that no path reaches is level ground behind an unseen wall, so it is floor (F-02)"
c['G-9']+="; the strip along the rim behind the unseen wall is floor too (F-02)"
d['new']=[];d['changes']=[];d['remarks']={}
json.dump(d,open(p,'w'),indent=1,ensure_ascii=False)
