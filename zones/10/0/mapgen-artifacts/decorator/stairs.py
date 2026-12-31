p='out/decor.svg'; s=open(p).read()
def flight(area,name,axis,a,b,lo,hi):
    global s
    L=[]
    for i,v in enumerate(range(a,b+1,6),1):
        d=f"M{v},{lo} V{hi}" if axis=='x' else f"M{lo},{v} H{hi}"
        L.append(f'<path id="stair-{name}-{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>')
    k=s.index(f'<g id="{area}"'); e=s.index('</g>',k)
    s=s[:e]+'\n'.join(L)+'\n'+s[e:]
flight('north-stairs','north-arm','x',1062,1206,412,484)
flight('north-stairs','to-hall','y',478,628,1208,1280)
flight('south-corridor','upper','y',1243,1387,1208,1280)
flight('south-corridor','lower','y',1428,1560,1208,1280)
flight('south-corridor','south-arm','x',1063,1213,1564,1636)
open(p,'w').write(s)
