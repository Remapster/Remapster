import math,re,json
u=(.5862,-.8102); v=(.8102,.5862)
def line(i,a,b,cls="rm-s-stair",lay="stairs"):
    return f'<path id="{i}" data-layer="{lay}" class="{cls}" d="M{a[0]:.0f},{a[1]:.0f} L{b[0]:.0f},{b[1]:.0f}"/>'
def flight(name,corner,s0,s1,n,sign):
    out=[]
    for k in range(n):
        s=(s0+(s1-s0)*k/(n-1))*sign
        p=(corner[0]+u[0]*s,corner[1]+u[1]*s)
        a=(p[0]+v[0]*2,p[1]+v[1]*2); b=(p[0]+v[0]*119,p[1]+v[1]*119)
        out.append(f"M{a[0]:.1f},{a[1]:.1f} L{b[0]:.1f},{b[1]:.1f}")
    return f'<path id="{name}" data-layer="stairs" class="rm-s-stair" d="{" ".join(out)}"/>'
cor=[flight("stairs.upper",(1191,712),6,48,9,1),flight("stairs.lower",(1173,736),27,69,9,-1)]
c=(727.5,1453.5);R=113.6
P=[(round(c[0]+R*math.cos(math.radians(-97.8+30*k))),round(c[1]+R*math.sin(math.radians(-97.8+30*k)))) for k in range(12)]
ar=['<path id="dais" data-layer="landmarks" class="rm-s-decoration" d="M'+' L'.join(f'{x},{y}' for x,y in P)+' Z"/>',
 '<circle id="dais.ring" data-layer="landmarks" class="rm-s-decoration" cx="728" cy="1454" r="78"/>',
 line("dais.step.west",(771,1348),(799,1308),"rm-s-decoration","landmarks"),
 line("dais.step.east",(816,1381),(844,1341),"rm-s-decoration","landmarks")]
t=[]
for k in range(1,10):
    f=k/9; a=(771+28*f,1348-40*f); b=(816+28*f,1381-40*f)
    m=((a[0]+b[0])/2+u[0]*7,(a[1]+b[1])/2+u[1]*7)
    t.append(f"M{a[0]:.1f},{a[1]:.1f} Q{m[0]:.1f},{m[1]:.1f} {b[0]:.1f},{b[1]:.1f}")
ar.append(f'<path id="stairs.dais" data-layer="stairs" class="rm-s-stair" d="{" ".join(t)}"/>')
s=open('out/decor.svg').read()
for g,x in(("arena",ar),("corridor",cor)):
    s=re.sub(rf'(<g id="{g}"[^>]*>).*?(</g>)',lambda m:m[1]+"\n"+"\n".join(x)+"\n"+m[2],s,flags=re.S)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json')); l=d["labels"][0]
l["arrow"].update(gap=270,length=72)
l["label"].update(align="center",valign="middle",offset=[236.6,-331.6])
l["note"]="exits.json: the exit label compose generates (rid:z508>zlm7); moved from the corridor to the end of the way behind the door"
json.dump(d,open('out/labels.json','w'),indent=1)
