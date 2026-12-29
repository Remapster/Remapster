import re
A={}
def a(k,n,floor,walls): A[k]=(n,floor,walls)
def hall(x,y,s=58): return f"M{x},{y} H{x+s} V{y+s} H{x} Z"
a('north-hall','North Hall',hall(995,803),{'t778a8':"M995,828 V803 H1053 V828",'t3f48b':"M1053,836 V861 H1028",'td98f3':"M1020,861 H995 V836"})
a('north-west-corridor','North-West Corridor',"M956,867 V862 H948 V820 H990 V828 H995 V836 H990 V844 H972 V862 H964 V867 Z",{'t5936d':"M956,867 V862 H948 V820 H990 V828 H995",'t22ece':"M964,867 V862 H972 V844 H990 V836 H995"})
a('north-east-corridor','North-East Corridor',"M1053,828 H1058 V820 H1100 V862 H1092 V867 H1084 V862 H1076 V844 H1058 V836 H1053 Z",{'t48ff3':"M1053,828 H1058 V820 H1100 V862 H1092 V867",'t54f94':"M1053,836 H1058 V844 H1076 V862 H1084 V867"})
a('north-west-hall','North-West Hall',hall(931,867),{'t1370f':"M931,892 V867 H956",'t4646e':"M964,867 H989 V925 H931 V900"})
a('north-east-hall','North-East Hall',hall(1059,867),{'t47d3e':"M1084,867 H1059 V925 H1117 V867 H1092"})
a('north-stairs','North Stairs',"M1020,861 V866 H1012 V926 H1020 V931 H1028 V926 H1036 V866 H1028 V861 Z",{'tce66c':"M1020,861 V866 H1012 V926 H1020 V931",'t82502':"M1028,861 V866 H1036 V926 H1028 V931"})
a('north-middle-hall','North Middle Hall',hall(995,931),{'t9af5a':"M1020,931 H995 V989 H1053 V931 H1028"})
a('west-corridor','West Corridor',"M892,931 V926 H884 V884 H926 V892 H931 V900 H926 V908 H908 V926 H900 V931 Z",{'t52ee0':"M892,926 H884 V884 H926 V892 H931",'tc0ca3':"M900,926 H908 V908 H926 V900 H931"})
a('west-hall','West Hall',"M884,931 H908 V963 H957 V1012 H989 V1020 H995 V1028 H989 V1036 H957 V1085 H835 V963 H884 Z",{'td41ee':"M995,1028 H989 V1036 H957 V1085 H835 V963 H884 V931 H892 V926",'t86968':"M995,1020 H989 V1012 H957 V963 H908 V931 H900 V926"})
a('centre-hall','Centre Hall',hall(995,995),{'t25b9f':"M995,1020 V995 H1053 V1020",'t4541c':"M1053,1028 V1053 H995 V1028"})
a('east-hall','East Hall',"M1164,1117 H1140 V1085 H1091 V1036 H1059 V1028 H1053 V1020 H1059 V1012 H1091 V963 H1213 V1085 H1164 Z",{'tb6f02':"M1053,1020 H1059 V1012 H1091 V963 H1213 V1085 H1164 V1117 H1156 V1122",'t330dd':"M1053,1028 H1059 V1036 H1091 V1085 H1140 V1117 H1148 V1122"})
a('east-corridor','East Corridor',"M1156,1117 V1122 H1164 V1164 H1122 V1156 H1117 V1148 H1122 V1140 H1140 V1122 H1148 V1117 Z",{'t2853f':"M1156,1122 H1164 V1164 H1122 V1156 H1117",'t5ec48':"M1148,1122 H1140 V1140 H1122 V1148 H1117"})
a('south-middle-hall','South Middle Hall',hall(995,1059),{'t94db5':"M1028,1117 H1053 V1059 H995 V1117 H1020"})
a('south-stairs','South Stairs',"M1020,1117 V1122 H1012 V1182 H1020 V1187 H1028 V1182 H1036 V1122 H1028 V1117 Z",{'tde060':"M1020,1187 V1182 H1012 V1122 H1020 V1117",'t67543':"M1028,1117 V1122 H1036 V1182 H1028 V1187"})
a('south-west-hall','South-West Hall',hall(931,1123),{'t1c618':"M964,1181 H989 V1123 H931 V1181 H956"})
a('south-east-hall','South-East Hall',hall(1059,1123),{'t4962a':"M1117,1148 V1123 H1059 V1181 H1084",'t068a2':"M1117,1156 V1181 H1092"})
a('south-west-corridor','South-West Corridor',"M956,1181 V1186 H948 V1228 H990 V1220 H995 V1212 H990 V1204 H972 V1186 H964 V1181 Z",{'te49aa':"M995,1220 H990 V1228 H948 V1186 H956 V1181",'tc44e1':"M995,1212 H990 V1204 H972 V1186 H964 V1181"})
a('south-east-corridor','South-East Corridor',"M1053,1220 H1058 V1228 H1100 V1186 H1092 V1181 H1084 V1186 H1076 V1204 H1058 V1212 H1053 Z",{'t3db54':"M1092,1181 V1186 H1100 V1228 H1058 V1220 H1053",'te2635':"M1084,1181 V1186 H1076 V1204 H1058 V1212 H1053"})
a('south-hall','South Hall',hall(995,1187),{'tdc9b3':"M995,1212 V1187 H1020",'t43bba':"M1028,1187 H1053 V1212",'t5d939':"M1053,1220 V1245 H995 V1220"})
def absL(d):
    x=y=0;o=[]
    for c,v in re.findall(r'([MHVZ])([\d,]*)',d):
        if c=='Z': o.append('Z');continue
        if c=='M': x,y=v.split(',')
        elif c=='H': x=v
        else: y=v
        o.append(('M' if c=='M' else 'L')+f'{x},{y}')
    return ' '.join(o)
s=re.sub(r'<g id=.*</g>\n','',open('drawing.svg').read(),flags=re.S)
g=''
for j,(k,(n,f,w)) in enumerate(A.items(),1):
    g+=f'<g id="{k}" data-name="{n}">\n<path id="floor-{j}" class="rm-f-floor_built" data-layer="floor-L0" d="{absL(f)}"/>\n'
    for i,d in w.items(): g+=f'<path id="wall-{i}" class="rm-s-wall_built" data-layer="walls" d="{absL(d)}"/>\n'
    g+='</g>\n'
open('out/drawing.svg','w').write(s.replace('</svg>',g+'</svg>'))
