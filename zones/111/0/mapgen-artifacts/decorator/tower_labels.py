import json
p='out/labels.json';o=json.load(open(p))
def s(i,gap,ln,off,al,va,pts=None):
    for l in o['labels']:
        if l['id'].endswith(i):
            l['arrow'].update(gap=gap,length=ln)
            l['label'].update(offset=off,align=al,valign=va);l.pop('leader',None)
            if pts is not None:l['leader']={"points":pts,"shape":"straight","start":"none"}
s('z33i',2,40,[-16,-38],'right','middle')
s('z33c',2,45,[60,-103],'center','middle')
s('z338',2,8,[74,-142],'center','middle',[[28,-50]])
s('z33a',2,30,[116,-4],'center','middle')
s('z33e',2,62,[-134,40],'right','middle',[[-28,22]])
s('z33g',-5,7,[-16,-252],'center','middle',[[21,-25],[21,-150]])
json.dump(o,open(p,'w'),indent=1)
