import re
exec(open('scratch/fit2.py').read().split("ar=unary_union")[0])
sh=Polygon([(36.2,19.3),(47.5,18),(58.8,17.7),(75.8,19.3),(75.8,23.9),(58.8,22.3),(47.5,22.6),(36.2,23.9)])
r=Polygon([(93.8,24.8),(69.8,10.3),(72.8,16),(72.8,20.3),(70.2,24.8),(66.2,31.3)])
l=Polygon([(18.2,24.8),(42.2,10.3),(39.2,16),(39.2,20.3),(41.8,24.8),(45.8,31.3)])
def pl(g,x,y,k,a):
    g=A.translate(g,-56,-20); g=A.scale(g,k,k,origin=(0,0)); g=A.rotate(g,a,origin=(0,0)); return A.translate(g,x,y)
led=L['ledge-8']; ar=unary_union([sh,l,r])
for k in (.6,.55,.5,.45,.4):
    b=None
    for x2 in range(1900,1941):
      for y in range(1364,1373):
        for a in range(-20,21,5):
          x=x2/2; g=pl(ar,x,y,k,a)
          c=g.distance(walls)-1.5
          if c<2: continue
          hl,hr=pl(l,x,y,k,a),pl(r,x,y,k,a)
          e=min(hl.distance(led),hr.distance(led))-1.5
          s=min(c,4)+min(e,4)-abs(y-1369)*.2-abs(a)*.03
          if b is None or s>b[0]: b=(round(s,2),x,y,a,round(c,1),round(e,1))
    print(k,b)
