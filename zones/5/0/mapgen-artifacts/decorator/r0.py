"""Bearclaw Pinnacle, the tunnel drops and the two hand-drawn exit arrows. Run: ./mgpy scratch/r0.py"""
import pathlib, re, math
from shapely.geometry import Polygon, Point
from shapely.ops import unary_union
ROOT = pathlib.Path(__file__).resolve().parent.parent
# back to front: left side (foot to top), right side (top to foot), inner ridge (top down), wash foot (right to left)
PEAKS = [
 # the highest
 dict(l=[(1132,1160),(1139,1140),(1144,1122),(1150,1108),(1153,1096),(1160,1085)],
      r=[(1160,1085),(1166,1094),(1169,1106),(1175,1117),(1179,1130),(1187,1143),(1193,1160)],
      i=[(1160,1087),(1161,1098),(1158,1110),(1162,1123),(1160,1137),(1163,1150)], w=[(1187,1154),(1181,1146),(1177,1160),(1170,1150)]),
 # the needle beside it
 dict(l=[(1121,1160),(1126,1142),(1131,1126),(1134,1112),(1140,1101)],
      r=[(1140,1101),(1145,1110),(1148,1122),(1153,1134),(1157,1150)],
      i=[(1140,1103),(1140,1113),(1137,1124),(1140,1136),(1139,1148)], w=[(1153,1150),(1149,1142),(1145,1156)]),
 # right
 dict(l=[(1174,1168),(1180,1152),(1187,1140),(1191,1128),(1199,1117)],
      r=[(1199,1117),(1205,1127),(1209,1138),(1216,1149),(1220,1162),(1226,1174),(1231,1188)],
      i=[(1199,1119),(1199,1131),(1196,1143),(1200,1156),(1198,1169),(1201,1180)], w=[(1223,1183),(1217,1174),(1213,1190),(1207,1177)]),
 # left shoulder
 dict(l=[(1105,1184),(1111,1166),(1117,1152),(1120,1141),(1126,1131)],
      r=[(1126,1131),(1132,1140),(1136,1152),(1143,1164),(1147,1180)],
      i=[(1126,1133),(1127,1144),(1124,1155),(1127,1167),(1126,1177)], w=[(1142,1179),(1137,1170),(1132,1186)]),
 # front
 dict(l=[(1129,1204),(1137,1188),(1145,1176),(1150,1163),(1160,1149)],
      r=[(1160,1149),(1167,1159),(1173,1172),(1181,1182),(1187,1194),(1193,1204)],
      i=[(1160,1151),(1161,1162),(1157,1173),(1161,1184),(1159,1195)], w=[(1183,1197),(1177,1188),(1172,1203),(1166,1191)]),
 # left, low
 dict(l=[(1093,1199),(1099,1186),(1103,1174),(1109,1163)],
      r=[(1109,1163),(1114,1172),(1118,1183),(1124,1197)],
      i=[(1109,1165),(1109,1174),(1107,1183),(1109,1192)], w=[(1119,1192),(1115,1186),(1112,1198)]),
]
def smooth(p, n=4):                      # Catmull-Rom, a hand's line through the points
    q=[p[0]]+p+[p[-1]]; out=[]
    for a,b,c,d in zip(q,q[1:],q[2:],q[3:]):
        for k in range(n):
            t=k/n
            out.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in (0,1)))
    return out+[p[-1]]
def brush(p, wide):                      # wide at the top, running out to a point
    p=smooth(p); n=len(p)-1; L=[];R=[]
    for k,(x,y) in enumerate(p):
        a,b=p[max(k-1,0)],p[min(k+1,n)]; h=math.hypot(b[0]-a[0],b[1]-a[1]); w=wide/2*(1-k/n)**.6
        nx,ny=-(b[1]-a[1])/h*w,(b[0]-a[0])/h*w
        L.append((x+nx,y+ny)); R.append((x-nx,y-ny))
    return Polygon(L+R[::-1]).buffer(0)
def d(g):
    out=''
    for q in getattr(g,'geoms',[g]):
        if q.geom_type=='Polygon' and q.area>1.5:
            out+='M'+' L'.join(f'{x:.1f} {y:.1f}' for x,y in q.simplify(.12).exterior.coords[:-1])+' Z '
    return out.strip()
wash,ink=[],[]
for k,p in enumerate(PEAKS):
    front=unary_union([Polygon(smooth(q['l'])+smooth(q['r'])).buffer(0) for q in PEAKS[k+1:]]) if PEAKS[k+1:] else Polygon()
    # the shaded side lies between the inner ridge and the right side, down to the first foot point
    r=[c for c in smooth(p['r']) if c[1]<p['w'][0][1]]
    i=[c for c in smooth(p['i']) if c[1]<p['w'][-1][1]]
    wash.append(Polygon(r+p['w']+i[::-1]).buffer(0).difference(front))
    for line,wide in ((p['l'][::-1],3.2),(p['r'],3.2),(p['i'],2)):
        ink.append(brush(line,wide).difference(front))
    ink.append(Point(p['r'][0]).buffer(1.5).difference(front))      # closes the tip
S='data-layer="landmarks"'
pin=[f'<path id="bearclaw-pinnacle-shade" {S} class="rm-f-rock" d="{d(unary_union(wash))}"/>',
     f'<path id="bearclaw-pinnacle" {S} class="rm-f-ink_deco" d="{d(unary_union(ink))}"/>']
D='data-layer="decorations"'
pin+=[f'<path id="arrow-z05c-shaft" {D} class="rm-s-leader" d="M1196,944 L1218,944"/>',
      f'<path id="arrow-z05c-head" {D} class="rm-f-label" d="M1234,944 L1218,939 L1218,949 Z"/>']
def drop(i,x,y,a,k=.3):
    return f'<use id="{i}" {D} href="#rm-one-way" x="{x-44*k:.1f}" y="{y-21*k:.1f}" width="{112*k:.1f}" height="{40*k:.0f}" transform="rotate({a} {x} {y})"/>'
new={'pinnacle-tunnels':pin+[drop('drop-pinnacle-north',1104,955,90),drop('drop-pinnacle-west',1060,1104,180)],
     'north-tunnels':[drop('drop-north',1360,699,90)],
     'east-tunnels':[drop('drop-east',1552,987,90)],
     'southeast-tunnels':[drop('drop-southeast',1349,1360,180)]}
f=ROOT/'out/decor.svg'; s=f.read_text()
s=re.sub(r'<(?:use|path) id="(?:drop-|arrow-z05|bearclaw-pinnacle)[^>]*/>\n','',s)
for g,items in new.items():
    s,n=re.subn(rf'(<g id="{g}"[^>]*>\n)(.*?)(</g>)',lambda m:m[1]+m[2]+'\n'.join(items)+'\n'+m[3],s,flags=re.S); assert n==1,g
f.write_text(s)
