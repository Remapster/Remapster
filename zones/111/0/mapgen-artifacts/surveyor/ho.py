import json
p='out/handoff.json'; d=json.load(open(p))
def rep(i,a,b):
    e=next(x for x in d if x['id']==i); assert a in e['text'],i; e['text']=e['text'].replace(a,b)
rep('tower-stairways','0.8 map units wide at first, 1.6 further down, to 7.9 from the centre','0.8 map units wide at first, 1.6 map units further down, to 7.9 map units from the centre')
rep('feiyin-gate','(u 300..304 and 320..326)','(300 to 304 and 320 to 326 map units east)')
rep('three-pits','The holes in the floor there are right.','The holes in the floor there are right. The regeneration ticket says to leave them drawn as ponds: whether large open shafts count as holes is not answered yet (#350).')
json.dump(d,open(p,'w'),indent=2,ensure_ascii=False)
