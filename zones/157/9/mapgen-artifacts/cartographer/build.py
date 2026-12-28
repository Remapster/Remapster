import re
W='rm-s-wall_built'
n=[0]
cov=' data-covered="no"'
def w(d,**k):
    n[0]+=1
    ex=''.join(f' data-{a}="{b}"' for a,b in k.items())
    return f'<path id="wall-{n[0]}" class="{W}" data-layer="walls"{ex} d="{d}"/>'
def led(i,d): return f'<path id="ledge-{i}" class="{W}" data-layer="walls" d="{d}"/>'
def f(i,layer,d): return f'<path id="floor-{i}" class="rm-f-floor_built" data-layer="{layer}"{cov if layer=="context" else ""} fill-rule="evenodd" d="{d}"/>'
def spiral(cx,cy): # the ones open to the west and north (NE, SE)
    P=lambda x,y:f'{cx+x},{cy+y}'
    hole=f'M{P(-18,0)} A18 18 0 1 0 {P(18,0)} A18 18 0 1 0 {P(-18,0)} Z'
    lobe=f'M{P(-2,-55)} C{P(-9,-45)} {P(-9,-26)} {P(0,-18)}'
    ctx=f'M{P(-55,0)} A55 55 0 0 1 {P(-2,-55)} C{P(-9,-45)} {P(-9,-26)} {P(0,-18)} A18 18 0 0 0 {P(-18,0)} Z'
    cut=f'L{P(-18,0)} A18 18 0 1 0 {P(0,-18)} C{P(-9,-26)} {P(-9,-45)} {P(-2,-55)}'
    return hole,lobe,ctx,cut
hNE,lNE,cNE,xNE=spiral(1216,832); hSE,lSE,cSE,xSE=spiral(1216,1216)
hSW='M814,1216 A18 18 0 1 0 850,1216 A18 18 0 1 0 814,1216 Z'
lSW='M777,1218 C787,1225 806,1225 814,1216'
cSW='M832,1271 A55 55 0 0 1 777,1218 C787,1225 806,1225 814,1216 A18 18 0 0 0 832,1234 Z'
main=('M850,780 L862,760 L876,754 L971,754 A55 55 0 1 1 1038,821 L1038,874 A52 52 0 0 1 1071,902 A67 67 0 0 1 1146,977 '
 'A52 52 0 0 1 1146,1071 L1146,1104 L1131,1112 L1124,1111 L1116,1116 L1111,1124 L1112,1131 L1104,1146 L1071,1146 '
 'A52 52 0 0 1 977,1146 A67 67 0 0 1 922,1126 L912,1138 L912,1166 L905,1186 L884,1198 A55 55 0 1 1 780,1198 L760,1186 L754,1172 L754,1077 '
 'A55 55 0 1 1 821,1010 L874,1010 A52 52 0 0 1 902,977 A67 67 0 0 1 977,902 A52 52 0 0 1 1010,874 L1010,821 '
 'A55 55 0 0 1 971,782 L882,782 L873,795 A55 55 0 1 1 850,780 Z '
 'M821,1038 A55 55 0 0 1 782,1077 L782,1166 L795,1175 A55 55 0 0 1 869,1175 L882,1166 L882,1136 L888,1118 L908,1106 '
 'A67 67 0 0 1 902,1071 A52 52 0 0 1 874,1038 Z M974,974 C990,968 1007,966 1024,966 C1041,966 1058,968 1074,974 C1080,990 1082,1007 1082,1024 C1082,1041 1080,1058 1074,1074 C1058,1080 1041,1082 1024,1082 C1007,1082 990,1080 974,1074 C968,1058 966,1041 966,1024 C966,1007 968,990 974,974 Z')
east=('M1268,850 L1288,862 L1294,876 L1294,971 A55 55 0 0 1 1294,1077 L1294,1172 L1288,1186 L1268,1198 '
 f'A55 55 0 1 1 1253,1175 L1266,1166 L1266,1077 A55 55 0 0 1 1266,971 L1266,882 L1253,873 '
 f'A55 55 0 1 1 1268,850 Z')
G=[
('hall','Hall',[f(1,'floor-L0',main),
  w('M1038,821 L1038,874 A52 52 0 0 1 1071,902 A67 67 0 0 1 1146,977 A52 52 0 0 1 1146,1071 L1146,1104 L1131,1112'),
  led(1,'M1131,1112 L1124,1111 L1116,1116 L1111,1124 L1112,1131'),
  w('M1112,1131 L1104,1146 L1071,1146 A52 52 0 0 1 977,1146 A67 67 0 0 1 922,1126'),
  w('M908,1106 A67 67 0 0 1 902,1071 A52 52 0 0 1 874,1038 L821,1038'),
  w('M821,1010 L874,1010 A52 52 0 0 1 902,977 A67 67 0 0 1 977,902 A52 52 0 0 1 1010,874 L1010,821'),
  w('M974,974 C990,968 1007,966 1024,966 C1041,966 1058,968 1074,974 C1080,990 1082,1007 1082,1024 C1082,1041 1080,1058 1074,1074 C1058,1080 1041,1082 1024,1082 C1007,1082 990,1080 974,1074 C968,1058 966,1041 966,1024 C966,1007 968,990 974,974 Z')]),
('basin','Basin',[w('M1131,1112 L1145,1122 L1174,1145 L1173,1160 L1160,1173 L1145,1174 L1122,1145 L1112,1131')]),
('north-chamber','North chamber',[w('M971,754 A55 55 0 1 1 1038,821'),w('M1010,821 A55 55 0 0 1 971,782')]),
('northwest-chamber','Northwest chamber',[w('M971,782 L882,782 L873,795 A55 55 0 1 1 850,780 L862,760 L876,754 L971,754'),
  led(2,'M836,830 L825,819 C827,816 827,814 827,811 C827,802 820,795 811,795 C802,795 795,802 795,811 C795,820 802,827 811,827 C814,827 816,827 819,825 L830,836')]),
('west-chamber','West chamber',[w('M754,1077 A55 55 0 1 1 821,1010'),w('M821,1038 A55 55 0 0 1 782,1077')]),
('southwest-stairs','Southwest stairs',[
  w('M782,1077 L782,1166 L795,1175 A55 55 0 0 1 869,1175 L882,1166 L882,1136 L888,1118 L908,1106'),
  w('M922,1126 L912,1138 L912,1166 L905,1186 L884,1198 A55 55 0 1 1 780,1198 L760,1186 L754,1172 L754,1077'),
  led(3,lSW),w(hSW)]),
('northeast-stairs','Northeast stairs',[f(2,'floor-L0',east),
  w('M1266,971 L1266,882 L1253,873 A55 55 0 1 1 1268,850 L1288,862 L1294,876 L1294,971'),led(4,lNE),w(hNE)]),
('east-chamber','East chamber',[w('M1294,971 A55 55 0 0 1 1294,1077'),w('M1266,1077 A55 55 0 0 1 1266,971')]),
('southeast-stairs','Southeast stairs',[
  w('M1294,1077 L1294,1172 L1288,1186 L1268,1198 A55 55 0 1 1 1253,1175 L1266,1166 L1266,1077'),led(5,lSE),w(hSE)]),
]
import math
def curves(d):
    # each arc as short cubic curves: compose cuts an arc into coarse pieces, a curve into fine ones
    out=[];cur=None
    for c,a in re.findall(r'([MLACZ])([^MLACZ]*)',d):
        v=[float(x) for x in re.findall(r'-?[0-9.]+',a)]
        if c=='A':
            r,_,_,lg,sw,x,y=v; x0,y0=cur
            dx,dy=x-x0,y-y0; q=math.hypot(dx,dy); r=max(r,q/2); h=math.sqrt(max(0,r*r-q*q/4))
            sg=1 if lg!=sw else -1
            cx,cy=(x0+x)/2-sg*h*dy/q,(y0+y)/2+sg*h*dx/q
            t0=math.atan2(y0-cy,x0-cx); t1=math.atan2(y-cy,x-cx); dt=t1-t0
            if sw and dt<0: dt+=2*math.pi
            if not sw and dt>0: dt-=2*math.pi
            cx,cy=round(cx),round(cy); q4=math.pi/(4 if r>20 else 2); g=math.radians(9)
            lo,hi=min(t0,t0+dt),max(t0,t0+dt)
            br=[j*q4 for j in range(-20,21) if lo+g<j*q4<hi-g]
            if dt<0: br.reverse()
            ts=[t0]+br+[t0+dt]; p=(x0,y0)
            for i in range(1,len(ts)):
                a0,a1=ts[i-1],ts[i]; k=4/3*math.tan((a1-a0)/4)*r
                e=(x,y) if i==len(ts)-1 else (round(cx+r*math.cos(a1)),round(cy+r*math.sin(a1)))
                c1=(p[0]-k*math.sin(a0),p[1]+k*math.cos(a0)); c2=(e[0]+k*math.sin(a1),e[1]-k*math.cos(a1))
                out.append('C'+' '.join(f'{round(u)},{round(w)}' for u,w in (c1,c2,e))); p=e
            cur=(x,y)
        else:
            out.append(c+a.strip())
            if v: cur=tuple(v[-2:])
    return ' '.join(out)
s=open('drawing.svg').read(); s=s[:s.index('</defs>')+7]+'\n</svg>\n'
body='\n'.join(f'<g id="{i}" data-name="{nm}">\n'+'\n'.join(x)+'\n</g>' for i,nm,x in G)
body=re.sub(r' d="([^"]*)"',lambda m:' d="'+curves(m[1])+'"',body)
open('out/drawing.svg','w').write(s.replace('</svg>',body+'\n</svg>'))
