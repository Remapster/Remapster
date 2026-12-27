# west halls + north hall: stairs at the loft's east end; east halls: west end
import subprocess
halls={'hall-north':(1057,1063.5,718,754,1,1),
 'hall-west-1':(993.5,999.5,846,882,1,1),'hall-west-2':(993.5,999.5,910,946,0,1),'hall-west-3':(993.5,999.5,974,1010,1,1),
 'hall-east-1':(1112.5,1118.5,846,882,1,0),'hall-east-2':(1112.5,1118.5,910,946,1,1),'hall-east-3':(1112.5,1118.5,974,1010,1,1)}
for g,(a,b,n,s,hn,hs) in halls.items():
    if g=='hall-north': a,b=1057.5,1063.5
    for name,on,y0,d in(('north',hn,n,4),('south',hs,s,-4)):
        if not on: continue
        p=' '.join(f'M{a},{y0+d*k+d//4} H{b}' for k in range(3))
        e=f'<path id="stairs-{g[5:]}-{name}" data-layer="stairs" class="rm-s-stair" d="{p}"/>'
        print(subprocess.run(['./mgpy','svgq.py','add',g,e],capture_output=True,text=True))
