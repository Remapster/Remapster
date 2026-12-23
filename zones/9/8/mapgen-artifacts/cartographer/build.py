import re
A={'n':'A58,58 0 0 1 '}
a=A['n']
W=[
('hub','wall-t1dcb0',f'M890,1030 L890,1043 L969,1043 {a}984,982 L980,973 L979,966 L979,890'),
('hub','wall-t7c014',f'M1005,890 L1005,969 {a}1066,984 L1075,980 L1082,979 L1158,979'),
('hub','wall-t7a40b',f'M1158,1005 L1079,1005 {a}1064,1066 L1068,1075 L1069,1082 L1069,1158'),
('hub','wall-t86f18',f'M1043,1158 L1043,1079 {a}982,1064 L973,1068 L966,1069 L890,1069'),
('north-rooms','wall-td376d','M979,890 L966,890 L966,838 L1018,838 L1018,851 L1030,851 L1030,838 L1082,838 L1082,851'),
('north-rooms','wall-td134b','M1082,941 L1082,954 L1030,954 L1030,877 L1018,877 L1018,890 L1005,890'),
('north-loop','wall-1','M1082,851 L1197,851 L1197,941 L1082,941'),
('north-loop','wall-2','M1082,877 L1171,877 L1171,915 L1082,915 Z'),
('east-rooms','wall-t18738','M1158,979 L1158,966 L1210,966 L1210,1018 L1197,1018 L1197,1030 L1210,1030 L1210,1082 L1197,1082'),
('east-rooms','wall-tba11d','M1107,1082 L1094,1082 L1094,1030 L1171,1030 L1171,1018 L1158,1018 L1158,1005'),
('east-loop','wall-3','M1197,1082 L1197,1197 L1107,1197 L1107,1082'),
('east-loop','wall-4','M1133,1082 L1171,1082 L1171,1171 L1133,1171 Z'),
('south-rooms','wall-ta9b3c','M1069,1158 L1082,1158 L1082,1210 L1030,1210 L1030,1197'),
('south-rooms','wall-t49b78','M966,1133 L966,1210 L1018,1210 L1018,1197 L1030,1197'),
('south-rooms','wall-tf9884','M966,1107 L966,1094 L1018,1094 L1018,1171 L1030,1171'),
('south-rooms','wall-t9f2fb','M1030,1171 L1030,1158 L1043,1158'),
('staircase','wall-tb0142','M883,1360 L883,1107 L966,1107'),
('staircase','wall-td6fe7','M909,1360 L909,1133 L966,1133'),
('west-rooms','wall-t0fed4','M890,1069 L890,1082 L838,1082 L838,1030 L851,1030 L851,1018 L838,1018 L838,966 L851,966'),
('west-rooms','wall-t87079','M941,966 L954,966 L954,1018 L877,1018 L877,1030 L890,1030'),
('west-loop','wall-5','M851,966 L851,851 L941,851 L941,966'),
('west-loop','wall-6','M877,877 L915,877 L915,966 L877,966 Z'),
]
d={i:p for _,i,p in W}
def fwd(*ids):
    out=''
    for i in ids: out+=' '+re.sub(r'^M\S+ ','',d[i]) if out else d[i]
    return out
# floor ring: clockwise from the west hall; two traced lines run the other way
rev=lambda s:'L'+' L'.join(re.findall(r'\d+,\d+',s)[::-1])
main=' '.join([d['wall-t1dcb0'],rev(d['wall-td376d']) if 0 else re.sub(r'^M','L',d['wall-td376d']),
 d['wall-1'],d['wall-td134b'],d['wall-t7c014'],d['wall-t18738'],d['wall-3'],d['wall-tba11d'],d['wall-t7a40b'],
 d['wall-ta9b3c'],rev(d['wall-t49b78']),rev(d['wall-td6fe7']),d['wall-tb0142'],d['wall-tf9884'],d['wall-t9f2fb'],
 d['wall-t86f18'],d['wall-t0fed4'],d['wall-5'],d['wall-t87079']]).replace('M','L')
main='M'+main[1:]
pts=main.split(' ');o=[]
for t in pts:                      # drop repeated joints
    if o and t[0]=='L' and t[1:]==re.sub('^[LM]','',o[-1]): continue
    o.append(t)
main=' '.join(o)+' Z M1082,877 L1082,915 L1171,915 L1171,877 Z M1133,1082 L1133,1171 L1171,1171 L1171,1082 Z M877,877 L877,966 L915,966 L915,877 Z'
names={'hub':'Hub and halls','north-rooms':'North rooms','north-loop':'North-east loop','east-rooms':'East rooms','east-loop':'South-east loop','south-rooms':'South rooms','staircase':'Staircase to Beaucedine','west-rooms':'West rooms','west-loop':'North-west loop'}
s=open('drawing.svg').read(); out=''
for g,n in names.items():
    out+=f'<g id="{g}" data-name="{n}">\n'
    if g=='hub': out+=f'<path id="floor-1" class="rm-f-floor_built" data-layer="floor-L0" d="{main}"/>\n'
    if g=='staircase': out+='<path id="floor-2" class="rm-f-floor_built" data-layer="context" d="M883,1360 L909,1360 L909,1395 L883,1395 Z"/>\n'
    for w in W:
        if w[0]==g: out+=f'<path id="{w[1]}" class="rm-s-wall_built" data-layer="walls" d="{w[2]}"/>\n'
    out+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',out+'</svg>'))
