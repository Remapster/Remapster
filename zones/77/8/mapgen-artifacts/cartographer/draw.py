import re
B='rm-s-wall_built'
def W(id,d,h=None,extra='',cls=B):
    t=f' data-trace="halls" data-h="{h}"' if h is not None else ''
    return f'<path id="{id}" class="{cls}" data-layer="walls"{t}{extra} d="{d}"/>'
def F(id,d,l=0): return f'<path id="{id}" class="rm-f-floor_built" data-layer="floor-L{l}" d="{d}"/>'
def square(n,y,ids,s):   # the two halls with a niche N, S and W; the way east at y+102..y+128
    top,bot,west,east2=ids
    a,b=y+102,y+128
    e=y+230
    fl=F(f'floor-{n}',f'M1093,{y} H1323 V{a} H1346 V{b} H1323 V{e} H1093 V{b} H1082 V{a} H1093 Z')
    return [fl,
     W(top,f'M1093,{a} V{y} H1323 V{a} H1346',0.0),
     W(west,f'M1093,{a} H1082 V{b} H1093',0.0),
     W(bot,f'M1093,{b} V{e} H1323 V{b} H1346',0.0)]
G={}
G['great-hall']=('Great Hall',[
 F('floor-great-hall','M712,778 H942 V976 H1067 V1011 H1090 V1037 H1067 V1072 H942 V1270 H712 Z'),
 W('wall-t6d8b8','M677,1009 H692 V994 H712 V778 H942 V976 H1067 V1011 H1090',4.4),
 W('wall-t019d5','M677,1039 H692 V1054 H712 V1270 H942 V1072 H1067 V1037 H1090',4.4)])
U=' data-unreached="1"'
ARC='A359,359 0 0 0 570,1278'
# ring: outer r 76, inner r 57 round (622,1024), a bulge at each diagonal
OUT='M692,994 A76,76 0 0 0 686,983 A17,17 0 0 0 663,960 A76,76 0 0 0 581,960 A17,17 0 0 0 558,983 A76,76 0 0 0 558,1065 A17,17 0 0 0 581,1088 A76,76 0 0 0 663,1088 A17,17 0 0 0 686,1065 A76,76 0 0 0 692,1054'
G['lower-west']=('Lower Hall',[
 F('floor-lower-west','M712,813 H613 L570,770 '+ARC+' L613,1235 H712 V1054 '+'H692 A76,76 0 0 1 686,1065 A17,17 0 0 1 663,1088 A76,76 0 0 1 581,1088 A17,17 0 0 1 558,1065 A76,76 0 0 1 558,983 A17,17 0 0 1 581,960 A76,76 0 0 1 663,960 A17,17 0 0 1 686,983 A76,76 0 0 1 692,994 H712 Z'),
 W('wall-tcb179','M712,813 H613 L570,770',0.0,U), W('wall-t8c440','M712,1235 H613 L570,1278',0.0,U),
 W('wall-piers','M570,770 '+ARC,None,U)])
G['dais']=('Dais',[
 F('floor-deck','M712,994 H692 V1009 H632 V1039 H692 V1054 H712 Z',1),
 W('wall-te1dda',OUT,6.0),
 W('wall-pit','M677,1009 A57,57 0 1 0 677,1039 H632 V1009 Z',None,' data-pit="1"')])
G['middle-corridor']=('Middle Corridor',[
 F('floor-middle-corridor','M1090,976 H1326 V1011 H1349 V1037 H1326 V1072 H1090 Z'),
 W('wall-taa6b9','M1090,1011 V976 H1326 V1011 H1349',2.4), W('wall-t893d8','M1090,1037 V1072 H1326 V1037 H1349',2.4)])
G['north-hall']=('North Hall',square('north-hall',653,('wall-t419d9','wall-t19d8c','wall-td07cf',0),0))
G['south-hall']=('South Hall',square('south-hall',1165,('wall-tbb4b8','wall-tdeaa0','wall-teba24',0),0))
G['north-corridor']=('North Corridor',[
 F('floor-north-corridor','M1346,720 H1512 V886 H1477 V909 H1451 V886 H1416 V816 H1346 Z'),
 W('wall-ta7ae8','M1346,755 V720 H1512 V886 H1477 V909',0.4), W('wall-t4e441','M1346,781 V816 H1416 V886 H1451 V909',0.4)])
G['south-corridor']=('South Corridor',[
 F('floor-south-corridor','M1346,1328 H1512 V1162 H1477 V1139 H1451 V1162 H1416 V1232 H1346 Z'),
 W('wall-tde2db','M1346,1293 V1328 H1512 V1162 H1477 V1139',0.4), W('wall-t949e7','M1346,1267 V1232 H1416 V1162 H1451 V1139',0.4)])
G['east-hall']=('East Hall',[
 F('floor-east-hall','M1349,909 H1579 V1139 H1349 Z'),
 W('wall-tda15b','M1349,1011 V909 H1451',0.0), W('wall-tddac5','M1349,1037 V1139 H1451',0.0),
 W('wall-t8f2ab','M1477,909 H1579 V1139 H1477',0.0)])
s=open('out/drawing.svg').read()
s=s[:s.index('</defs>')+7]+'\n'
for k,(n,els) in G.items(): s+=f'<g id="{k}" data-name="{n}">\n'+'\n'.join(els)+'\n</g>\n'
open('out/drawing.svg','w').write(s+'</svg>\n')
s=open('out/drawing.svg').read(); n=0
for k in ('floor','wall'):
    for i in dict.fromkeys(re.findall(rf'id="({k}-[^"]*)"',s)):
        if re.match(r'wall-t[0-9a-f]{5}$',i): continue
        n+=1; s=s.replace(f'id="{i}"',f'id="{k}-{n}"'); print(k,n,i)
open('out/drawing.svg','w').write(s)
