import math,re,subprocess
s=open('drawing.svg').read()
def d(i): return re.search(r'id="%s"[^>]* d="M([^"]*)"'%i,s).group(1)
w=d('wall-1')+' L'+d('wall-t2655f')+' L'+d('wall-2')
p=open('out/decor.svg').read()
p=re.sub(r'<path id="water\.pool".*?/>\n?','',p)
out=[f'<path id="water.pool" data-layer="water" class="rm-f-pond" d="M{w} Z"/>',
 '<path id="island-tower" data-layer="landmarks" class="rm-f-rock" d="M1053.8,987 L1058.2,987 L1061,989.8 L1061,994.2 L1058.2,997 L1053.8,997 L1051,994.2 L1051,989.8 Z"/>']
for i,(x,y,r) in enumerate([(1040,942,7),(1003,978,7),(1044,1047,7),(1113,1021,7),(1133,1046,9),(1076,1070,7),(1093,1069,9)],1):
    pts=[]
    for k in range(14):
        a=math.radians(-90+k*180/7); q=r if k%2==0 else r*.35
        pts.append(f'{x+q*math.cos(a):.1f},{y+q*math.sin(a):.1f}')
    out.append(f'<path id="palm-{i}" data-layer="decorations" class="rm-f-tree" d="M'+' L'.join(pts)+' Z"/>')
p=p.replace('data-name="Garden">\n','data-name="Garden">\n'+'\n'.join(out)+'\n')
open('out/decor.svg','w').write(p)
