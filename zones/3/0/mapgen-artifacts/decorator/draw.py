import subprocess, sys
def add(area, xml):
    r = subprocess.run(['./mgpy','svgq.py','add',area,xml],capture_output=True,text=True)
    print((r.stdout+r.stderr).strip())
def pl(id, pts, layer='decorations', cls='rm-s-decoration'):
    return f'<path id="{id}" class="{cls}" data-layer="{layer}" d="{pts}"/>'
def d(pts, close=False):
    return 'M'+' L'.join(f'{x},{y}' for x,y in pts)+(' Z' if close else '')
P='rm-f-paper rm-s-decoration'
for side in 'west','east':
    m=(lambda p:p) if side=='west' else (lambda p:[(2048-x,y) for x,y in p])
    for end,dy in ('fore',0),('aft',522):
        n=f'{end}-{side}'
        t=lambda p:[(x,y+dy) for x,y in m(p)]
        up=[(531,768),(525,751),(536,725),(561,715),(586,725),(597,751),(591,768)]
        rim=[(541,768),(541,748),(549,736),(561,731),(573,736),(581,748),(581,768)]
        flip=lambda p:[(x,1577-y) for x,y in p]
        add('deck',pl(f'baskets-{n}',d(t(up))+' '+d(t(flip(up)))))
        add('deck',pl(f'basket-rims-{n}',d(t(rim))+' '+d(t(flip(rim)))))
        add('deck',pl(f'beam-{n}',d(t([(492,768),(754,768),(754,809),(492,809)]),True),cls=P))
        add('deck',pl(f'beam-lashing-{n}',d(t([(594,768),(594,809)]))+' '+d(t([(624,768),(624,809)]))))
add('bow',pl('beam-bow',d([(1005,256),(1043,256),(1043,570),(1005,570)],True),cls=P))
add('bow',pl('beam-lashing-bow','M1005,374 L1043,374 M1005,387 L1043,387'))
add('stern',pl('beam-stern',d([(1005,1460),(1043,1460),(1043,1792),(1005,1792)],True),cls=P))
add('stern',pl('beam-lashing-stern','M1005,1606 L1043,1606 M1005,1620 L1043,1620'))
h=[]
for y0,y1 in (938,1013),(1041,1115),(1143,1218):
    for x0,x1 in (930,1019),(1029,1118):
        h.append(d([(x0,y0),(x1,y0),(x1,y1),(x0,y1)],True))
add('deck',pl('hatches',' '.join(h)))
add('deck',pl('mast-foot',d([(996,862),(996,933),(1052,933),(1052,862)])))
add('deck',pl('mast',d([(1015,881),(1033,881),(1041,896),(1033,911),(1015,911),(1007,896)],True),'landmarks','rm-f-paper rm-s-building'))
