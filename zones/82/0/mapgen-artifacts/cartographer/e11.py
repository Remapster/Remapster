import re,json
p='out/drawing.svg'; s=open(p).read()
def sub(a,b):
    global s
    assert s.count(a)==1,(a[:50],s.count(a)); s=s.replace(a,b)
def between(start,end,mid):
    """in floor-1 only: replace what lies between two runs of points"""
    global s
    i=s.index('id="floor-1"'); i=s.index(start,i); j=s.index(end,i)
    assert j<s.index('/>',i)
    s=s[:i]+start+mid+s[j:]
# K-7: the floor's edge runs along wall-58
between('L1329,977 L1343,970 ','L1343,886 L1338,881','L1351,970 L1351,960 L1348,953 L1348,929 L1345,907 ')
# J-9: along wall-59
between('L1200,1140 L1214,1130 ','L1233,1103 L1226,1089','L1216,1130 L1216,1118 ')
# holes of the land that is gone
sub(' M1403,868 L1406,857 L1412,857 L1416,863 L1415,868 L1406,871 Z','') if s.count(' M1403,868')==1 else None
i=s.index('id="floor-1"')
for h in ('M1287,1171 L1287,1165 L1292,1159 L1303,1162 L1307,1168 L1307,1174 L1300,1178 L1294,1177 Z ',):
    sub(h,'')
for k in ('wall-33','wall-35','wall-tfe06f','floor-2','wall-67','wall-68'):
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%k,'',s); assert n==1,k
open(p,'w').write(s)

h=json.load(open('out/handoff.json')); by={e['id']:e for e in h}
def put(i,t,box):
    e=by[i]; e['text']=t; e['applies_to']={'box':box}; e.pop('meant',None)
put('palisade-k7',"The palisade wall-58 closes the way east, and the map ends there (E-11): the land behind it is gone from the drawing on purpose, floor, walls and rock (wall-35, wall-tfe06f), though the game map shows it. Decorator: whatever stands or is named in this box east of wall-58 goes too. Spore Hollow is unsure: see the surveyor's spore-hollow-name.",[1352,785,1548,972])
put('palisade-j9',"The palisade wall-59 closes the way to the pond land, and the map ends there (E-11): floor and walls behind it (wall-33) are gone on purpose, and so is the hole for the pond at (1297, 1168). Decorator: the pond and all else in this box go too.",[1217,1104,1360,1232])
put('palisade-e11',"The palisade wall-60 closes the west way, whose exit is gone, and the map ends there (E-11): floor-2, wall-67 and wall-68 behind it are gone on purpose. No exit label or arrow, and nothing else west of x 576.",[434,1326,575,1394])
e=by['places-as-they-were']
e['text']="Places of the table that stay as they were: 10 and 15 lost trees only. 6 and 8 lost only crystal lines, and lie in the land behind the palisades that is now left out. At place 4 the crystal line is gone and the rock spike follows the traced line."
h.append({"id":"lake-north-shore-stays","for":["decorator","reviewer"],"applies_to":{"box":[911,545,1150,646]},"text":"The north shore of Lake Mechieume (wall-1) stays, with paler lines: nobody reaches it in the original either, and rocks close it, no gate, wall or palisade, so E-11 does not apply."})
json.dump(h,open('out/handoff.json','w'),indent=1,ensure_ascii=False)
