import json,re
R='./'
L={k:[tuple(p) for p in v] for k,v in json.load(open(R+'scratch/lines.json')).items()}
def ends(k,a=None,b=None):
    if a: L[k].insert(0,a)
    if b: L[k].append(b)
ends('aN0',(563,615),(633,685)); ends('aS0',(557,616),(632,691))
ends('bN0',(660,711)); ends('bS0',(653,712)); ends('bN2',None,(886,685)); ends('bS2',None,(888,691))
ends('cN0',(947,776),(915,888)); ends('cS0',(941,776),(908,888))
L['dS0']=[(855,941),(847,940),(831,940),(822,943),(815,946),(812,951),(812,961)]
L['dN0']=[(856,946),(852,947),(844,950),(834,947),(825,949),(822,953),(820,958),(820,964)]
ends('eN0',(664,1044),(586,1074)); ends('eS0',(662,1038),(584,1069))
ends('fN0',(531,1162)); ends('fS0',(525,1160)); ends('fN1',None,(724,1335)); ends('fS1',None,(716,1334))
ends('gN0',(998,941)); ends('gS0',(998,947)); ends('gN1',None,(1238,941)); ends('gS1',None,(1240,948))
s=open(R+'drawing.svg').read()   # the placed drawing: safe to run again
P='<path id="%s" class="rm-s-wall" data-layer="walls" d="M%s"/>\n'
d=lambda v:' L'.join('%d,%d'%p for p in v)
L['gN0'].pop(0);L['gS0'].pop(0);L['cN0'].pop(0);L['cS0'].pop(0);L['dN0'].pop(0);L['dS0'].pop(0)
L['eN0'].pop(0);L['eS0'].pop(0);L['eN0'].pop();L['eS0'].pop();L['fN0'].pop(0)
assert L['bN1'][-1]==(842,685); L['bN1'][-1]=(841,683)
assert L['bN2'][:2]==[(850,688),(856,688)]; L['bN2'][:2]=[(850,686)]
new=''.join(P%('ledge-%d'%(30+i),d(v)) for i,v in enumerate(L.values()))
s,n=re.subn(r'(<g id="road-banks"[^>]*>\n)[\s\S]*?(</g>)',lambda m:m[1]+new+m[2],s); assert n==1
# the cliff that runs 3 px beside the ridge's middle goes onto it, with the floor's edge
for old in ('1294,1007','1304,1005','1320,1005'): print(old,s.count(old))
i=s.index('1304,1005'); print(s[i-60:i+80])
s=s.replace('1304,1005','1304,1002').replace('1320,1005','1320,1002')
ch=[[(594,938),(626,944)],[(1262,1010),(1276,1010),(1294,1005)],[(1320,1002),(1349,1003),(1424,1009)]]
s=s.replace('1294,1008','1294,1005')
sp=''.join(P%('wall-%d'%(301+i),d(v)) for i,v in enumerate(ch))
s=re.sub(r'(<g id="drogarogas-spine"[\s\S]*?)(</g>)',lambda m:m[1]+sp+m[2],s,count=1)
s=s.replace('<g id="road-banks"','<g id="west-ridge" data-name="West ridge">\n'+P%('wall-304',d([(512,722),(532,771),(560,809)]))+'</g>\n<g id="road-banks"')
open(R+'out/drawing.svg','w').write(s)
print({('ledge-%d'%(30+i)):k for i,k in enumerate(L)})
