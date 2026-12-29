import subprocess,re
def line(a,b,c,d):
    r=subprocess.run(['./mgpy','measure.py','profile',*map(str,(a,b,c,d)),'--trim','lower','--step','0.5'],capture_output=True,text=True); return r.stdout or r.stderr
print(line(862,1013,878,1013)[:900])
def grid(u0,v0,u1,v1):
    o=subprocess.run(['./mgpy','measure.py','grid',*map(str,(u0,v0,u1,v1)),'--step','0.5','--trim','lower'],capture_output=True,text=True).stdout
    return [[float('nan') if x=='-' else float(x) for x in l.split()[1:]] for l in o.splitlines() if re.match(r'\s*\d+(\.\d+)?\s',l)]
def worst(p):  # most rise in 0.5 px, 1 px, 2 px, 3 px of the way
    return [round(max((b-a for a,b in zip(p,p[k:])),default=0),1) for k in (1,2,4,6)]
print('west: y, rise within .5/1/2/3 px')
for y in range(1002,1048): 
    g=grid(864,y,876,y+0.4); print(y,worst(g[0]))
print('east: x')
for x in range(1066,1112):
    g=grid(x,1056,x+0.4,1068); print(x,worst([r[0] for r in g]))
