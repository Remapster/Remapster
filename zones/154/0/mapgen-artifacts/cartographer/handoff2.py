import json
p='out/handoff.json'
h=json.load(open(p))
for e in h:
    if e['id']=='chamber-shelf':
        e['text']="Rock shelves stand along the walls of the pond chamber: in the east, x 929 to 944, about 2 yalms above the floor (4.0 to 6.1), and in the west, x 848 to 855, about 3 to 4 yalms. They have no ledge line, as in the last drawing: they lie against the wall and the game map draws none. By W-05 the east one could have a ledge; I left it for the reviewer to judge."
        e['applies_to']={"box":[846,866,948,918]}
    if e['id']=='neck-step-northeast':
        e['text']+=" compose gives its lower side only a faint shadow, as the height map has a gap in the tunnel just north of it."
json.dump(h,open(p,'w'),indent=2,ensure_ascii=False)
