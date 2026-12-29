import re,sys
def P(s): return [tuple(map(int,p.split(','))) for p in s.split()]
def d(pts,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
def mir(pts): return [(x,1976-y) for x,y in pts]
W={}  # area -> [(id,pts,closed)]
F={}; C={}
# --- north ring
w1=P("937,631 937,659 965,659 983,641 1001,641 1019,659 1093,659 1111,641 1129,641 1147,659 1147,677 1129,695 1129,769 1147,787 1193,787 1193,836")
w2=P("1175,836 1175,805 1147,805 1129,823 1111,823 1093,805 1019,805 1001,823 983,823 965,805 873,805 873,905")
w3=P("855,905 855,787 965,787 983,769 983,695 965,677 919,677 919,631")
i1=P("1019,677 1001,695 1001,769 1019,787 1093,787 1111,769 1111,695 1093,677")
W['north-ring']=[('wall-tcd459',w1,0),('wall-tecc1a',w2,0),('wall-tb1f27',w3,0),('wall-t56c08',i1,1)]
F['north-ring']=[w1+w2+w3,i1]
C['north-ring']=["919,631 919,595 937,595 937,631","1175,836 1175,872 1193,872 1193,836"]
# --- south ring
s1=P("873,1071 873,1171 901,1171 919,1153 937,1153 955,1171 1029,1171 1047,1153 1065,1153 1083,1171")
s2=P("1083,1189 1065,1207 1065,1281 1083,1299 1083,1317 1065,1335 1047,1335 1029,1317 955,1317 937,1335")
s3=P("919,1335 901,1317 901,1299 919,1281 919,1207 901,1189 855,1189 855,1071")
i2=P("955,1189 937,1207 937,1281 955,1299 1029,1299 1047,1281 1047,1207 1029,1189")
W['south-ring']=[('wall-td6e91',s1,0),('wall-ta7472',s2,0),('wall-tf3ec4',s3,0),('wall-tc9c21',i2,1)]
F['south-ring']=[s1+s2+s3,i2]
C['south-ring']=["919,1335 919,1371 937,1371 937,1335","1083,1171 1119,1171 1119,1189 1083,1189"]
# --- west hall and its corridor
o=P("839,979 763,979 745,961 727,961 709,979 709,997 727,1015 745,1015 763,997 839,997")
W['west-hall']=[('wall-tec56f',o,0),('wall-t639ed',P('763,979 763,982'),0),('wall-tb4e1f',P('763,997 763,994'),0)]; F['west-hall']=[o]
# --- great hall
nw=P("855,905 843,905 826,918 826,966 839,979")
nn=P("873,905 886,905 899,918 972,918")
ne=P("940,950 985,905 1011,905 1011,915 1160,915")
em=P("1160,933 1011,933 1011,956 1018,963 1018,979 1129,979 1129,1028")
es=P("1111,1028 1111,997 1018,997 1018,1013 1011,1020 1011,1071 985,1071 940,1026")
up=P("932,942 956,918"); pil=P("926,936 940,950 926,964 912,950")
W['great-hall']=[('wall-t0ccce',nw,0),('wall-tf7885',mir(nw),0),('wall-t38a0a',nn,0),('wall-t45372',mir(nn),0),
 ('wall-t520e7',ne,0),('wall-tf16f0',em,0),('wall-t88a99',es,0),
 ('ledge-t4ea1c',up,0),('ledge-t301e3',mir(up),0),('wall-t682c4',pil,1),('wall-t59a0c',mir(pil),1)]
F['great-hall']=[nw[::-1]+nn+ne[1:]+em+es[:-1]+mir(nn)[::-1]+mir(nw),pil,mir(pil)]
C['great-hall']=["1160,915 1196,915 1196,933 1160,933","1129,1028 1129,1064 1111,1064 1111,1028"]
J={'north-ring':["937,631 934,631","919,631 922,631","1193,836 1190,836","1175,836 1178,836"],
 'south-ring':["1083,1171 1083,1174","1083,1189 1083,1186","937,1335 934,1335","919,1335 922,1335"],
 'great-hall':["1160,915 1160,918","1160,933 1160,930","1129,1028 1126,1028","1111,1028 1114,1028"]}
q=1
for a in J:
  for p in J[a]: W[a].append((f'wall-{q}',P(p),0)); q+=1
names={'north-ring':'North Ring','south-ring':'South Ring','west-hall':'West Hall','great-hall':'Great Hall'}
import itertools
k=itertools.count(1)
def fid(): return next(k)
out=''
for a,nm in names.items():
  out+=f'<g id="{a}" data-name="{nm}">\n'
  for i,c in enumerate(C.get(a,[])):
    out+=f'<path id="floor-{fid()}" class="rm-f-floor_built" data-layer="context"{' data-covered="no"' if a=='south-ring' else ''} d="{d(P(c),1)}"/>\n'
  out+=f'<path id="floor-{fid()}" class="rm-f-floor_built" data-layer="floor-L0" fill-rule="evenodd" d="{" ".join(d(p,1) for p in F[a])}"/>\n'
  for i,p,c in W[a]:
    out+=f'<path id="{i}" class="rm-s-wall_built" data-layer="walls" d="{d(p,c)}"/>\n'
  out+='</g>\n'
f='out/drawing.svg'; t=open('drawing.svg').read(); t=t[:t.index('</defs>')+7]+'\n</svg>\n'
open(f,'w').write(t.replace('</svg>',out+'</svg>'))
