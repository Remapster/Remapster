import json
p='out/drawing.svg'; s=open(p).read()
a='M1114,1005 L1117,1005 L1121,1015 L1118,1018 L1111,1010'
b='M1110,1007 L1112,1006 L1117,1007 L1121,1015 L1118,1018 L1114,1014 Z'
assert s.count(a)==1 and s.count('L1114,1003 L1123,1004')==1 or s.count('1114,1003')==2, 'layout'
s=s.replace(a,b).replace('1114,1003','1114,1002').replace('1123,1004','1123,1003')
open(p,'w').write(s)
h=json.load(open('out/handoff.json'))
for e in h:
    if e['id']=='hollow-northeast':
        e['text']='Hollow about 4 yalm deep in the northeast way, steep on every side, with one closed ledge round it (F001). It keeps its floor and has no pit or hole mark: nothing goes on below. People can only drop into it, and walk past it on the west side. The game map does not draw it.'
        e['meant']=True
json.dump(h,open('out/handoff.json','w'),indent=1)
json.dump([{'id':'F001','reply':'fixed','text':'ledge-5 is now one closed natural outline along the rim, with the floor kept in it and no pit or hole mark. The wall beside it (wall-t54e68) and the floor edge moved 1 px north there, so that the two lines stay apart. The handoff hollow-northeast is marked as meant.','changed':['ledge-5','wall-t54e68','floor-1']}],open('out/replies.json','w'),indent=1)
r=open('out/report.md').read()
r=r.replace('# Report: 129/16, round r0\n\nNo remarks and no findings to answer.','# Report: 129/16, round r1\n\n- F001, fixed: the ledge at the hollow in the northeast way is one closed outline now. The wall north of it moved 1 px north to keep the lines apart.\n- No remarks to answer. Nothing else changed since r0.')
r=r.replace('and on the steep sides of the hollow','and round the hollow')
open('out/report.md','w').write(r)
