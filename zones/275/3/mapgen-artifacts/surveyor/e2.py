import json
d=json.load(open('out/trim.json'))
t=d['trims'][0]
t['target']=[{"source":"main"}]
w="ledge on the wall block at the %s side of the west hall, %s yalm over the floor there; nobody gets up there"
def n(b,h,s,y): return {"op":"notfloor","box":b,"h":h,"why":w%(s,y)}
i=[k for k,o in enumerate(t['ops']) if 'me1_wal_obj08' in o.get('names',[])][0]
t['ops'][i:i+1]=[n([200,306,207.4,313.6],[165.5,173],"north","6"),n([200,326.4,207.4,334],[165.5,173],"south","6"),
 n([210,306,218,313.8],[171,180],"north","5 to 10"),n([210,326.2,218,334],[171,180],"south","5 to 10")]
json.dump(d,open('out/trim.json','w'),indent=1)
