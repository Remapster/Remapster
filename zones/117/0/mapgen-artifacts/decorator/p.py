import json
s=open('scratch/gen.py').read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r('.buffer(3.5','.buffer(4.5')
r('(28,661),(37,671),(48,669),(58,661),(64,649),(69,660),(67,674),(59,688),(56,704)','(28,661),(37,671),(46,672),(50,660),(56,651),(64,639),(70,652),(69,666),(61,684),(57,704)')
r("('m',1045,1224,.9,0),('h',1140,1264,1.08,0),('h',1177,1268,.95,1)","('m',1033,1230,.9,0),('h',1103,1254,1.05,1),('h',1142,1266,.95,0)")
r("('h',728,1160","('h',737,1158"); r("1114,1514,.92","1121,1513,.92")
open('scratch/gen.py','w').write(s)
D=json.load(open('labels.json')) if json.load(open('labels.json')).get('labels') else json.load(open('out/labels.json'))
L={l['id'][-4:]:l for l in D['labels']}
def ex(i,a,ang,off,al,va,note):
    l=L[i]; l['anchor']['map']=a; l['arrow'].update(angle=ang,gap=14,length=76)
    l['label'].update(offset=off,align=al,valign=va); l['note']=note
ex('z392',[894,350],270,[-248,-94],'left','middle','gamemap: printed at (642, 309); moved a few px to stay between two grid lines')
ex('z396',[1440,996],0,[127,12],'left','middle','gamemap: printed at (1684, 1005)')
ex('z390',[994,1632],90,[62,160],'center','middle','gamemap: printed at (1056, 1789)')
ex('z394',[1430,542],270,[0,-158],'center','middle','exits: Maze of Shakrami; the game map does not print it')
D['labels']=list(L.values())+[
{"id":"crag","type":"building","anchor":{"map":[1196,740]},"label":{"text":"Crag of Mea","offset":[290,-100],"align":"left","valign":"middle"},"leader":{"points":[[50,-50]],"shape":"straight","start":"none"},"note":"gamemap: printed at (1609, 677); nearer to it, with its leader"},
{"id":"ahropahgo-pass","type":"region","anchor":{"map":[1136,1300]},"label":{"text":"Ahropahgo Pass","offset":[0,0],"align":"center","valign":"middle"},"note":"gamemap: printed at (1082, 1322); moved to stay clear of the walls"}]
json.dump(D,open('out/labels.json','w'),indent=1)
