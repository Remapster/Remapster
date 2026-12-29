t=open('scratch/draw.py').read()
t=t.replace("cnt={}\ndef i(p)","""# ledges stop at a bridge's landing; a lower bank under a bridge goes to walls-hidden
from shapely.ops import linemerge
br=[Polygon(f) for f,_ in A[n]['l1']]
new=[]
for pre,cls,x,tag,c in A[n]['walls']:
    if pre!='ledge': new.append((pre,cls,x,tag,c)); continue
    ln=LineString(c+[c[0]] if tag=='polygon' and c[0]!=c[-1] else c); top=any(LineString(q).equals(ln) or ln.equals(q) for q in T)
    hit=[g for g in br if g.intersects(ln)]
    if not hit: new.append((pre,cls,x,'polyline',[(round(a),round(b)) for a,b in ln.coords])); continue
    for g in hit:
        h=ln.intersection(g); ln=ln.difference(g)
        if not top:
            for q in getattr(h,'geoms',[h]):
                if q.length>3: new.append((pre,cls,' HID','polyline',[(round(a),round(b)) for a,b in q.coords]))
    ln=linemerge(ln) if ln.geom_type=='MultiLineString' else ln
    for q in getattr(ln,'geoms',[ln]):
        if q.length>4: new.append((pre,cls,x,'polyline',[(round(a),round(b)) for a,b in q.coords]))
A[n]['walls']=new
cnt={}
def i(p)""")
t=t.replace("""data-layer="walls" class="{cls}"{x} points""","""data-layer="{'walls-hidden' if x==' HID' else 'walls'}" class="{cls}"{x.replace(' HID','')} points""")
t=t.replace('data-layer="context" class','data-layer="context" data-covered="no" class')
open('scratch/draw.py','w').write(t)
