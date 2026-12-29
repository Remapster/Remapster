import re
p='out/drawing.svg'; s=open(p).read()
def P(a,close=False): return 'M'+' L'.join(f'{x},{y}' for x,y in a)+(' Z' if close else '')
def setd(i,a,close=False):
    global s
    s,n=re.subn(rf'(id="{i}"[^>]* d=")[^"]*',lambda m:m[1]+P(a,close),s); assert n==1,i
def rm(i):
    global s
    s,n=re.subn(rf'<path id="{i}"[^>]*/>\n','',s); assert n==1,i
box=lambda a,b,c,d:[(a,b),(c,b),(c,d),(a,d)]
O=[(-9,-27),(9,-27),(27,-9),(27,9),(9,27),(-9,27),(-27,9),(-27,-9)]
def at(c,a): return [(c[0]+x,c[1]+y) for x,y in a]
NW,NE,SW,SE=(956,864),(1084,864),(956,992),(1084,992)
for f,c in(('floor-1',NW),('floor-9',NE),('floor-17',SW),('floor-20',SE)): setd(f,at(c,O),True)
for i in('floor-2','floor-10','wall-7','wall-8','wall-15','wall-16'): rm(i)
J=7 # half a doorway, line to line
# quarter runs between two openings
se=[(27,J),(27,9),(9,27),(J,27)]
sw=[(-J,27),(-9,27),(-27,9),(-27,J)]
nw=[(-27,-J),(-27,-9),(-9,-27),(-J,-27)]
ne=[(J,-27),(9,-27),(27,-9),(27,-J)]
setd('wall-4',at(NW,se)); setd('wall-5',at(NW,sw)); setd('wall-6',at(NW,nw[:3]+ne[1:]))
setd('wall-12',at(NE,ne[:3]+se[1:])); setd('wall-13',at(NE,sw)); setd('wall-14',at(NE,nw))
setd('wall-18',at(SW,ne)); setd('wall-19',at(SW,se[:3]+sw[1:3]+nw[1:]))
setd('wall-21',at(SE,ne[:3]+se[1:])); setd('wall-22',at(SE,sw)); setd('wall-23',at(SE,nw))
def corr(f,a,b,t1,t2,b0):
    setd(f,b0,True); setd(t1,a); setd(t2,b)
corr('floor-24',[(983,855),(1057,855)],[(983,873),(1057,873)],'wall-t716d9','wall-t86194',box(983,855,1057,873))
corr('floor-25',[(983,983),(1057,983)],[(983,1001),(1057,1001)],'wall-t6bf92','wall-t478c4',box(983,983,1057,1001))
corr('floor-26',[(947,891),(947,965)],[(965,891),(965,965)],'wall-t73ce7','wall-t13dec',box(947,891,965,965))
corr('floor-27',[(1075,891),(1075,965)],[(1093,891),(1093,965)],'wall-t8e362','wall-t63f44',box(1075,891,1093,965))
corr('floor-28',[(1075,1019),(1075,1101)],[(1093,1019),(1093,1101)],'wall-t0d346','wall-t7f81c',box(1075,1019,1093,1101))
setd('floor-3',box(895,855,929,873),True); setd('floor-11',box(1075,803,1093,837),True)
for i in('floor-3','floor-11'): s=s.replace(f'id="{i}"',f'id="{i}" data-covered="no"')
n=[(1068,1101),(1052,1114),(1036,1101),(1001,1101)]
w=[(1001,1136),(1014,1152),(1001,1168),(1001,1203)]
so=[(1036,1203),(1052,1190),(1068,1203),(1103,1203)]
e=[(1103,1168),(1090,1152),(1103,1136),(1103,1101)]
setd('floor-29',n+w+so+e,True); setd('wall-t5929c',[(1077,1101)]+n+w+so+e+[(1091,1101)])
open(p,'w').write(s)
