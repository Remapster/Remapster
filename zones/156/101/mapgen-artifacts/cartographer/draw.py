import re
M=lambda pts:[(x,2048-y) for x,y in pts]
d=lambda p,c=False:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if c else '')
W=lambda i,p,c=False:f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(p,c)}"/>'
hallN=[(649,915),(787,799),(872,768),(962,768),(1047,799),(1116,857),(1161,935),(1169,977),(1169,992),(1191,992)]
outN=[(1128,792),(1282,792),(1333,819),(1440,919),(1536,973),(1642,974)]
arcN=[(1191,807),(1215,809),(1262,819),(1303,837),(1350,869),(1377,901),(1399,939),(1411,969),(1418,1006),(1402,1006),(1400,970),(1386,943),(1368,906),(1341,877),(1302,849),(1256,829),(1215,821),(1191,819)]
top=[(405,915)]+hallN+[(1191,819),(1128,819)]+outN
fl=d(top+M(top)[::-1],True)+' '+d(arcN[::-1],True)+' '+d(M(arcN),True)
g={'dais':[W('wall-t7b493',[(621,915),(405,915),(405,1133),(621,1133)]),
  W('ledge-tc9895',[(621,915),(621,973),(724,973)]),W('ledge-t16bd1',M([(621,915),(621,973),(724,973)]))],
 'hall':[f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{fl}"/>'],'forecourt':[]}
for ids,p in [(('wall-t8d83f','wall-t1ddb1'),[(621,915)]+hallN[:2]),(('wall-t548e0','wall-tf8fc7'),hallN[1:3]+[(917,768)]),(('wall-tc1fe7','wall-tcf5eb'),[(917,768)]+hallN[3:])]:
  g['hall']+=[W(ids[0],p),W(ids[1],M(p))]
for ids,p,c in [(('wall-t1e15a','wall-tfc134'),[(1191,992),(1191,819)],0),(('wall-t034f9','wall-tc40bb'),[(1191,819),(1128,819)],0),
 (('wall-1','wall-2'),[(1128,819),(1128,792)],0),(('wall-taab46','wall-t983d1'),outN[:2],0),
 (('wall-t7e5bf','wall-t79895'),outN[1:],0),(('wall-t98ad1','wall-tc0be9'),arcN,1)]:
  g['forecourt']+=[W(ids[0],p,c),W(ids[1],M(p),c)]
g['forecourt'].append(W('wall-3',[(1642,974),(1642,1074)]))
s=open('drawing.svg').read()
n={'dais':'Dais','hall':'Hall','forecourt':'Forecourt'}
b=''.join(f'<g id="{k}" data-name="{n[k]}">\n'+'\n'.join(v)+'\n</g>\n' for k,v in g.items())
open('out/drawing.svg','w').write(s.replace('</svg>',b+'</svg>'))
