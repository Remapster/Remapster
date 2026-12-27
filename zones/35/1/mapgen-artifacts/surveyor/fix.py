import json
d=json.load(open('out/trim.json'))
_,b,g=d['trims']
for t in b['target'][:2]: t['h']=[-1,1]
b['ops'].append({"op":"drop","names":["si_tua_crjo1"],"why":"the four bridges, shown in the main trim"})
H=[-60,130]
g['ops']+= [{"op":"drop","box":x,"h":H,"why":w} for x,w in [
 ([0,0,247,512],"everything west of the two halls: only ceilings at this height"),
 ([265,0,512,512],"everything east of the two halls: only ceilings at this height"),
 ([247,0,265,214],"the way north of the halls: only ceilings at this height"),
 ([247,250,265,294],"the rooms between the halls: only ceilings at this height")]]
b['ops']+= [{"op":"drop","box":x,"h":H,"why":w} for x,w in [
 ([0,155,218,512],"west of the crossings: shown in the main trim"),
 ([294,155,512,512],"east of the crossings: shown in the main trim"),
 ([230,155,282,512],"between the crossings: shown in the main trim")]]
json.dump(d,open('out/trim.json','w'),indent=1)
