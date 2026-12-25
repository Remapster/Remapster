import json,re
p='out/drawing.svg';t=open(p).read()
def sub(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
t,n=re.subn(r'<path id="floor-5"[^>]*/>\n','',t);assert n==1
sub('L991,902 L1114,902 L1114,896"','L991,902 L1114,902 L1114,896 L1127,896"')
sub('L966,998 L877,998 L877,1005 L851,1005 L851,979 L877,979 L877,986 L966,986','L966,998 L877,998 L870,1005 L858,1005 L851,998 L851,986 L858,979 L870,979 L877,986 L966,986')
sub('d="M966,998 L877,998 L877,1005 L851,1005 L851,979 L877,979 L877,986"','d="M966,998 L877,998 L870,1005 L858,1005 L851,998 L851,986 L858,979 L870,979 L877,986"')
open(p,'w').write(t)
json.dump([
{"id":"F003","reply":"fixed","text":"The brief names no exit or passage here, so the way is closed like the west one. floor-5 is gone, and wall-tba533 now runs across the end of the floor at y 896. The dashed sides under the gallery stay. The game map still draws a way north here; the handoff says so.","changed":["floor-5","wall-tba533"]},
{"id":"F004","reply":"partly","text":"The chamber now has cut corners, and floor-3 follows the same line. The drawing of 99/5 is not in my sandbox, so I took the corners from this map's walls: 7 px cuts inside the same box, (858, 979) to (851, 986) and alike. Please compare with 99/5. If its cuts differ, send me its points and I will match them.","changed":["wall-t28ed5","floor-3"]}],open('out/replies.json','w'),indent=1)
p='out/handoff.json';H=json.load(open(p))
for h in H:
    if h['id']=='north-way':
        h['for']=['decorator','reviewer']
        h['text']='The low way north has no exit: nothing lies beyond y 896 in the zone, and the brief lists none. Its floor ends there with a wall across, like the low way west (F003). The game map still draws a way going on to the north-east; it is left out on purpose. The sides under the gallery are dashed.'
        h['applies_to']={'box':[1105,896,1130,938]}
    if h['id']=='west-walkway': h['text']+=' The chamber has cut corners, taken from its walls here, to match its twin on 99/5 (F004).'
json.dump(H,open(p,'w'),indent=1)
p='out/report.md';r=open(p).read()
r,n=re.subn(r'- \*\*North way \(I-7\)\.\*\*.*\n','',r);assert n==1
open(p,'w').write(r+'''
## Round r2

- **F003**, fixed: the low way north is closed with a wall at y 896, like the one west. The game map still draws a way there, but the zone has nothing behind it.
- **F004**, partly: the west chamber has cut corners now. They come from this map's walls, because I cannot see the drawing of 99/5. Whether the two match needs a look.
''')
