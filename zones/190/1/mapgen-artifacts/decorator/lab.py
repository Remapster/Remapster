import json
p="out/labels.json";d=json.load(open(p))
L={l["id"][-4:]:l for l in d["labels"]}
def s(k,ang,gap,off,note,al=None):
    l=L[k];l["arrow"]={"angle":ang,"gap":gap,"length":84};l["label"]["offset"]=off
    if al:l["label"]["align"]=al
    l["note"]=note
s("z5a0",270.0,52,[0,-147],"gamemap: printed at (1033, 425), one name between both arrows; the exits are 304 px apart, so each has its own (E-05)")
s("z5a2",270.0,44,[0,-155],"gamemap: printed at (1033, 425), one name between both arrows; the exits are 304 px apart, so each has its own (E-05)")
s("z5a4",0.0,68,[166,0],"gamemap: printed at (1743, 606), arrow to the east; moved up to the end of the drawn way. exits.json gives the arrow as west, but the way and the game map go east","left")
json.dump(d,open(p,"w"),indent=2)
