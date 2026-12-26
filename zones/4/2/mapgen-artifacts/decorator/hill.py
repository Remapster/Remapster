import re,math
def bez(p,n=9):
    # Catmull-Rom through points
    q=[p[0]]+p+[p[-1]];o=[]
    for i in range(1,len(q)-2):
        a,b,c,d=q[i-1:i+3]
        for k in range(n):
            t=k/n
            o.append(tuple(.5*(2*b[j]+(c[j]-a[j])*t+(2*a[j]-5*b[j]+4*c[j]-d[j])*t*t+(3*b[j]-a[j]-3*c[j]+d[j])*t**3) for j in(0,1)))
    return o+[p[-1]]
def stroke(p,w,w0=.35):
    o=bez(p,4);L=[];R=[]
    for i,(x,y) in enumerate(o):
        a=o[max(0,i-1)];b=o[min(len(o)-1,i+1)];dx,dy=b[0]-a[0],b[1]-a[1];h=math.hypot(dx,dy) or 1
        t=i/(len(o)-1);v=w/2*(w0+(1-w0)*min(1,t/.2))*(1 if t<.35 else ((1-t)/.65)**.8)+.1
        L.append((x-dy/h*v,y+dx/h*v));R.append((x+dy/h*v,y-dx/h*v))
    return 'M'+' L'.join('%.1f,%.1f'%q for q in L+R[::-1])+' Z'
S=[([(984,1180),(977,1194),(970,1210),(962,1226),(952,1241)],3.2),([(984,1180),(991,1194),(998,1208),(1004,1220),(1012,1232)],3.2),
([(984,1182),(986,1194),(982,1204),(984,1214),(981,1226)],2.2),([(976,1198),(977,1208),(973,1218),(972,1228)],1.8),([(997,1207),(995,1216),(997,1226)],1.6)]
wash='M984,1182 L991,1195 L998,1209 L1005,1223 L1000,1221 L998,1233 L994,1226 L990,1238 L987,1229 L982,1234 L984,1214 L982,1204 L986,1194 Z'
g='<path id="hill.south" data-layer="landmarks" class="rm-f-rock" d="%s"/>\n<path id="hill.south.lines" data-layer="landmarks" class="rm-f-ink_deco" d="%s"/>'%(wash,' '.join(stroke(*s) for s in S))
s=open('out/decor.svg').read()
s=re.sub(r'<path id="hill\.south\.lines"[^>]*/>\n','',s);s=re.sub(r'<use id="hill\.south-2"[^>]*/>\n','',s)
s,n=re.subn(r'<(use|path) id="hill\.south"[^>]*/>',lambda m:g,s);print(n)
s=re.sub(r'(id="stairs\.pier"[^>]* d=")[^"]*','\\1M986,946 L1000,946',s)
open('out/decor.svg','w').write(s)
