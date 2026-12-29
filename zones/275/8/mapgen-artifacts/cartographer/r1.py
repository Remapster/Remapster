import re,json
s=open('out/drawing.svg').read()
P=lambda p,z=False:'M'+' L'.join(f'{x},{y}' for x,y in p)+(' Z' if z else '')
def setd(i,p,z=False):
    global s
    s,n=re.subn(rf'(<path id="{i}"[^>]*? d=")[^"]*"',lambda m:m[1]+P(p,z)+'"',s); assert n==1,i
def sides(a,b,ax):
    "sides of a straight corridor from opening a to opening b, centre ax: (low side, high side), each a to b"
    def one(k): return [(a,ax+6*k),(a+5,ax+6*k),(a+5,ax+9*k),(b-5,ax+9*k),(b-5,ax+6*k),(b,ax+6*k)]
    return one(-1),one(1)
H=lambda a,b,c:sides(a,b,c)
def V(a,b,c): return tuple([(y,x) for x,y in q] for q in sides(a,b,c))
r=lambda q:q[::-1]
# corridors: low/high side (north/south or west/east)
c1n,c1s=H(947,1029,768); c2w,c2e=V(795,877,1056)
abn,abs_=H(891,965,1024); cdn,cds=H(891,965,1152)
acw,ace=V(1051,1125,864); bdw,bde=V(1051,1125,992)
mw,me=V(979,1133,1120)
nwi=[(794,787),(794,792),(791,792),(791,823),(763,823),(763,826)]
nwo=[(763,838),(763,841),(809,841),(809,792),(806,792),(806,787)]
mho=[(1037,954),(1032,954),(1032,951),(983,951),(983,992),(986,992),(986,997)]
mhi=[(998,997),(998,992),(1001,992),(1001,969),(1032,969),(1032,966),(1037,966)]
swi=[(858,1179),(858,1184),(855,1184),(855,1207),(827,1207),(827,1210)]
swo=[(827,1222),(827,1225),(873,1225),(873,1184),(870,1184),(870,1179)]
sho=[(986,1179),(986,1184),(983,1184),(983,1289),(1096,1289),(1096,1286),(1101,1286)]
shi=[(1101,1274),(1096,1274),(1096,1271),(1001,1271),(1001,1184),(998,1184),(998,1179)]
setd('wall-tbb5b5',[(794,685),(778,685),(762,701),(762,771),(778,787)]+nwi)
setd('wall-t1907f',nwo+[(822,787),(835,774),(896,774),(896,762),(921,787),(947,787)]+c1s+[(1029,777),(1047,795)]+c2w
 +[(1037,877),(1037,918),(1047,928),(1037,938)]+mho+[(983,997),(965,1015)]+r(abn)+[(891,1015),(873,997),(855,997),(837,1015),(837,1033),(855,1051)]+acw
 +[(855,1125),(837,1143),(837,1161),(855,1179)]+swi)
setd('wall-tc33f9',[(947,710)]+c1n+[(1029,759),(1047,741),(1065,741),(1083,759),(1083,777),(1065,795)]+c2e+[(1077,877),(1088,887),(1099,877),(1114,877)])
setd('wall-t30b34',abs_+[(965,1033),(983,1051)]+bdw+[(983,1125),(965,1143)]+r(cdn)+[(891,1143),(873,1125)]+r(ace)+[(873,1051),(891,1033)],True)
setd('wall-t8232e',swo+[(873,1179),(891,1161)]+cds+[(965,1161),(983,1179)]+sho+[(1101,1303),(1116,1318),(1168,1318),(1176,1326),(1192,1326),(1200,1318),(1252,1318),(1267,1303),(1267,1286)])
setd('wall-t739b6',shi+[(1001,1179),(1019,1161),(1019,1143),(1001,1125)]+r(bde)+[(1001,1051),(1019,1033),(1019,1015),(1001,997)]+mhi+[(1037,979),(1077,979),(1088,969),(1099,979)]+mw+[(1101,1133),(1101,1159),(1126,1184),(1114,1184),(1114,1244),(1101,1257),(1101,1274)])
setd('wall-t14b33',[(1126,877),(1139,877),(1139,918),(1129,928),(1139,938),(1139,979)]+me+[(1152,1133),(1159,1126),(1178,1126)])
def octa(cx,cy): return [(cx+x,cy+y) for x,y in((-9,-27),(9,-27),(27,-9),(27,9),(9,27),(-9,27),(-27,9),(-27,-9))]
fl={'floor-4':nwi+nwo,'floor-6':c1n+r(c1s),'floor-7':octa(1056,768),'floor-8':c2w+r(c2e),'floor-9':mho+mhi,
'floor-10':octa(864,1024),'floor-11':octa(992,1024),'floor-12':octa(864,1152),'floor-13':octa(992,1152),
'floor-14':abn+r(abs_),'floor-15':cdn+r(cds),'floor-16':acw+r(ace),'floor-17':bdw+r(bde),'floor-18':swi+swo,'floor-20':sho+shi,'floor-21':mw+r(me)}
for k,v in fl.items(): setd(k,v,True)
ctx=['floor-2','floor-3','floor-5','floor-19','floor-23','floor-25','floor-26']
for i in ctx:
    s,n=re.subn(rf'<path id="{i}" (?!data-covered)',f'<path id="{i}" data-covered="no" ',s); assert n==1
open('out/drawing.svg','w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='corridor-width': e['text']="The corridors are 18 px wide, on the edge of the walkable floor, as on the other maps of the zone. Each narrows to the door's 12 px at its ends, for 5 px where it meets a hall or a round chamber. These small steps in the walls are the doorways and are meant."
json.dump(h,open('out/handoff.json','w'),indent=1)
t=open('out/report.md').read()
t=t.replace("- Corridors are 12 px wide, as between their walls in 3D. The game map draws about 20 px, and the traced floor 18 px.","- Corridors are 18 px wide since round r1, with doorways of 12 px at their ends. The game map draws no narrower doorways.").replace("round r0\n\nFirst drawing. There were no remarks and no findings.","rounds r0 and r1\n\n## Round r1\n- F002: corridors widened from 12 to 18 px, on the edge of the walkable floor; doorways stay at 12 px. The five round chambers grew by 5 px on each side for the same reason.\n- F004: the ways past all seven passages now have solid sides.\n- No remarks.")
open('out/report.md','w').write(t)
json.dump([
{"id":"F002","reply":"fixed","text":"Every corridor now has its walls on the edge of the walkable floor, 18 px apart. Only the doorways at the corridor ends are 12 px wide, over a depth of 5 px. The walls of the five round chambers moved out to the edge of the walkable floor too, so that they fit the corridors.","changed":["wall-tbb5b5","wall-t1907f","wall-tc33f9","wall-t739b6","wall-t30b34","wall-t8232e","wall-t14b33"]+list(fl)},
{"id":"F004","reply":"fixed","text":"data-covered=\"no\" is on the five floors named, and on floor-5 and floor-19, the two west passages, so that all seven stay in one style.","changed":ctx}],open('out/replies.json','w'),indent=1)
