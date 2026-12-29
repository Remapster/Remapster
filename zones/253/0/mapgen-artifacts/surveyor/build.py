import sys
ABOVE=float(sys.argv[1])
import json
d=json.load(open('trim.json'));T={t['name']:t for t in d['trims']}
gone=lambda s:s.get('box') in GONE
GONE=[[256,153,276,190],[276,153,318.5,190],[318.5,158,326,170],[318.5,170,326,190],[337,200,379,249],[349,201,366,222],[337,218,343,226],[379,238,392,250],[322,270,343,284],[322,284,343,316.5],[336.5,312,343,342],[331,337,343,342],[194,378.5,198,387],[257,226,278,254],[246,263,268,279]]
S,U,M,P=(T[n] for n in('surface','tunnels','ridge-middle','ridge-upper'))
S['exclude']=[s for s in S['exclude'] if not gone(s)]
U['target']=[s for s in U['target'] if not gone(s)]
def sel(h,b):return {"source":"main","box":b,"h":h}
low=[sel([-10,30],[172,256,232,309]),sel([30,45],[184,288,191,309]),sel([30,40],[202,297,207.5,309])]
mid=[sel([30,57],[172,262,191.9,288]),sel([30,57],[191.9,262,232,304]),sel([30,57],[207.5,304,217,309]),sel([30,57],[178,256,184,262])]
upp=[sel([57,104],[184,256,232,295])]
S['exclude']+=low+mid+upp
i=[i for i,q in enumerate(U['target']) if q['box']==[170,276,200,310]][0]
U['target'][i:i+1]=low
S['exclude']=[q for q in S['exclude'] if q['box']!=[170,276,200,310]]
M['target']+=mid;P['target']+=upp
for o in U['ops']:
    if o.get('box')==[192,284,232,303]: o['box']=[208,284,232,303]
for o in M['ops']:
    if o.get('box')==[168,257,182,280]: pass
M['ops'].insert(10,{"op":"cut","box":[208.5,304,210.5,309],"h":35,"why":"the foot of the falls over the mouth of the tunnel here"})
M['ops'].insert(11,{"op":"cut","box":[182,282.5,191,287],"h":40,"why":"the low ceiling over the closed end of the tunnel here"})
for t in(M,P): t['why']=t['why'].split(';')[0]
# H-8: the tunnel from Bearclaw Pinnacle south is gone, and with it the cuts at fixed heights made for it
U['ops']=[o for o in U['ops'] if 'Bearclaw' not in o['why']]
S['ops'].append({"op":"notfloor","names":["enkei_coi01_m","enkei_coo01_m","enkei_st01_m","enkei_st02_m"],"why":"the mountains around the fields: hilltops nobody can reach"})
import numpy as np
H=np.load('scratch/H.npy');Mk=np.load('scratch/M.npy')
W1="land behind the cliffs, on which the mountains stand: hilltops nobody can reach, outside the fields of the game map"
NF=[([102,214,172,306],52,"the west field goes up to 50.5 yalms, the land behind its cliffs starts at 59: "),
([160,310,264,394],45,"the south-west field goes up to 42 yalms, the land behind its cliffs starts at 59: "),
([232,208,284,284],185,"the field at H-8 goes up to 181 yalms, the land behind its cliffs starts at 189: "),
([260,188,324,298],12,""),([228,268,312,316],15.8,""),([324,254,364,276],27.9,""),([236,350,320,372],16.3,""),([380,222,410,272],32,""),
([230,190,258,244],156,""),([270,134,314,148],117,""),([348,302,362,324],4.6,""),([156,176,180,256],56,""),([366,206,380,228],68,""),
([310,188,338,212],82.6,""),([302,148,322,156],116,""),([348,260,368,280],52,""),([308,174,316,306],12,""),([286,340,306,350],16,""),
([150,198,188,252],56,""),([172,214,196,250],56,""),([280,341,286,350],15.1,""),([172,294,176,304],57.1,""),([311,168,320,176],117,""),([320,275,352,281],25,""),([356.5,293,362,302],24,"")]
v,u=np.mgrid[0:2048,0:2048]/4
for b,h,w in NF:
    S['ops'].append({"op":"notfloor","box":b,"h":[h,300],"why":w+W1})
    q=Mk&(u>=b[0])&(u<b[2])&(v>=b[1])&(v<b[3])&(H>=h)
    if q.sum()>8: print('TOUCHES reached',b,h,q.sum()/16,u[q].min(),u[q].max(),v[q].min(),v[q].max(),H[q].min(),H[q].max())
rest=[o for o in U['ops'] if o.get('above')!=3]
U['ops']=[{"op":"cut","above":ABOVE,"why":"the snow fields, rock and tunnel ceilings over the tunnels"}]+rest
G=M['ops'][0];assert G['h']==57
wy=G['why']
M['ops'][0:1]=[dict(G,box=b) for b in([168,256,194,318],[199,256,232,318],[194,266.5,199,318])]+[dict(G,box=[194,256,199,266.5],h=66,why="the tunnel climbs here to a closed end under the upper storey: cut between that end's floor and ceiling")]
for o in M['ops']:
    if o.get('box')==[182,282.5,191,287]:o['h']=38
    if o.get('box')==[194,266,206,270]:o['box']=[199,266,206,270]
for b,h in(([194,266.5,199,269.2],44),([195.2,282.2,198,285],52)): M['ops'].insert(8,dict(G,box=b,h=h))
for b in([210,266.5,211.5,269.5],[203,275.5,205.5,278]): P['ops'].insert(8,dict(P['ops'][0],box=b,h=80))
end=sel([57.1,74],[194,256,199,261.5])
M['target']=[q for q in M['target'] if q['box']!=[191.9,262,232,304]]+[sel([30,57],[191.9,262,232,297]),sel([30,57],[207.5,297,232,304]),end]
P['exclude']=[end]
for t in(M,P):
    pass
json.dump(d,open('out/trim.json','w'),indent=1)
def rep(L):
    o=[]
    for s in L:
        b=s.get('box');m=lambda b,h:{"source":"main","box":b,"h":h}
        if b==[326,158,352,191]:o+=[m([326,158,345,191],[60,111]),m([345,158,352,191],[60,101])]
        elif b==[362,268,376,288]:o+=[m([362,268,376,280],[0,50]),m([362,280,376,288],[0,36])]
        elif b==[253,337,285,350]:o+=[m([253,337,268,350],[0,55]),m([268,337,279,350],[-5,35]),m([279,337,285,350],[-5,15])]
        elif b==[229,176,246,191]:o+=[m([229,176,239,191],[130,185]),m([239,176,246,191],[130,155])]
        else:o.append(s)
    return o
S['exclude']=rep(S['exclude']);U['target']=rep(U['target'])
json.dump(d,open('out/trim.json','w'),indent=1)
