import re,json
out=[]
P=lambda i,d:out.append(f'<path id="{i}" class="rm-f-pond" data-layer="water" d="{d}"/>')
P('water.pond-north','M1153,997 L1138,997 L1132,1006 L1027,1006 L995,973 L960,973 L952,962 L952,893 L1142,893 L1142,935 L1153,952 Z')
P('water.pond-south','M1153,1051 L1138,1051 L1132,1042 L1027,1042 L995,1075 L960,1075 L952,1086 L952,1155 L1142,1155 L1142,1113 L1153,1096 Z')
n=0
def S(name,pts):
    global n; n+=1
    out.append(f'<path id="stair.{name}-{n}" class="rm-s-stair" data-layer="stairs" d="M'+' L'.join(f'{x},{y}' for x,y in pts)+'"/>')
m=lambda half:half+[(x,2048-y) for x,y in reversed(half)]
for x in range(994,1025,6): S('platform',m([(x-39,973),(x,1012)])[:2]+[(x-12,1024)]+[(x,1036),(x-39,1075)])
for a,s in ((937,(915,1002)),(943,(922,1003)),(949,(925,1000)),(955,(928,997)),(962,(931,993))): S('chamber-west',[s,(a,1024),(s[0],2048-s[1])])
S('bridge-east',[(1132,1006),(1132,1018),(1138,1024),(1132,1030),(1132,1042)])
S('bridge-east',m([(1136,1000),(1136,1012),(1145,1020)]))
S('bridge-east',m([(1147,997),(1141,1004),(1152,1015)]))
s=open('decor.svg').read()
s=re.sub(r'(<g id="chamber"[^>]*>\n)',lambda k:k[1]+'\n'.join(out)+'\n',s)
open('out/decor.svg','w').write(s)
json.dump({"units":"px","labels":[{"id":"door.elevator","type":"door","anchor":{"map":[505,1024]},
 "label":{"text":"Elevator\nRa'Kaznar\nInner Court","offset":[-85,-112],"align":"right"},
 "leader":{"points":[],"shape":"straight","start":"dot"},
 "note":"brief: exit to Ra'Kaznar Inner Court (276), handed on as lift-closed; Elevator by E-10 and N-02"}]},open('out/labels.json','w'),indent=1)
