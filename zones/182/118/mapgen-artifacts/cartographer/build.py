CX,CY=1016,1044
mx=lambda P:[(2*CX-x,y) for x,y in P]
my=lambda P:[(x,2*CY-y) for x,y in P]
south=lambda P:[(CX+(y-CY),CY-(x-CX)) for x,y in P]   # west way turned to the south
s=lambda P,z='':'M'+' L'.join(f'{x},{y}' for x,y in P)+(' Z' if z else '')
# west half of the pit's rock side, from the ramp to the middle of the balcony
rock=[(900,1026),(900,1019),(889,1019),(889,1002),(897,1002),(903,977),(949,931),(957,927),(971,927),(971,905),(981,911),(985,928),(992,934),(1003,936),(1009,933)]
rim=[(982,962),(974,979),(951,1002),(933,1010),(933,1026)]   # arena edge, north to west ramp
north=rock+mx(rock)[::-1]+mx(rim)[::-1]+rim
srock=[(900,1062),(900,1069),(889,1069),(889,1086),(897,1086),(903,1111),(949,1157),(974,1163),(974,1171),(991,1171),(991,1160),(998,1160)]
srim=[(998,1127),(982,1127),(974,1109),(951,1086),(933,1078),(933,1062)]
sw=srock+srim; se=mx(sw)
up=[(900,1026),(885,1026),(885,1031),(875,1031),(875,1024),(811,1024)]
way=up+my(up)[::-1]
box=[(811,1024),(709,1024),(709,1064),(811,1064)]
E,S=mx,south
hall=[(981,911),(981,769),(1051,769),(1051,911)]
rimS=[(933,1026)]+rim[::-1][1:]
arena=[(900,1026)]+rim[::-1]+mx(rim)+[(1132,1026)]+E(way)[1:-1]+[(1132,1062)]+mx(srim)[::-1]+[(1034,1160)]
sway=S(way)
if sway[0][0]<CX: sway=sway[::-1]
arena+=sway[1:-1]+[(998,1160)]+srim+[(900,1062)]+way[::-1][1:-1]
balc=rock[10:]
hallf=hall+mx(balc)[1:]+balc[::-1][:-1]
g=[]
F=lambda i,P:f'<path id="{i}" class="rm-f-floor_built" data-layer="floor-L0" d="{s(P,1)}"/>'
W=lambda i,P,z='',a='':f'<path id="{i}" class="rm-s-wall_built" data-layer="walls"{a} d="{s(P,z)}"/>'
U=' data-unreached="1"'; PIT=' data-pit="1"'
def G(i,n,*e): g.append(f'<g id="{i}" data-name="{n}">\n'+'\n'.join(e)+'\n</g>')
G('arena','Arena',F('floor-1',arena),W('wall-t4f3c4',north,1,PIT),W('wall-t947ec',sw,1,PIT),W('wall-t6abdb',se,1,PIT))
G('west-way','West way',F('floor-2',box),W('wall-t9ab85',way),W('wall-1',box,'',U))
G('east-way','East way',F('floor-3',E(box)),W('wall-t9b3f3',E(way)),W('wall-2',E(box),'',U))
G('south-way','South way',F('floor-4',S(box)),W('wall-td4460',S(way)),W('wall-3',S(box),'',U))
G('north-hall','North hall',F('floor-5',hallf),W('wall-t78ca4',hall,'',U))
t=open('drawing.svg').read()
open('out/drawing.svg','w').write(t.replace('</svg>','\n'.join(g)+'\n</svg>'))
