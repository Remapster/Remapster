# Halls are plain squares, corridors straight sided; one wall line at each doorway, the gap as wide as the door.
import re
W={}; F={}; N={}
def area(g,name,floor,walls): N[g]=name; F[g]=floor; W[g]=walls
def hall(cx,cy,r=29): return f"M{cx-r},{cy-r} L{cx+r},{cy-r} L{cx+r},{cy+r} L{cx-r},{cy+r} Z"
# floor: one outline per connected part
P=lambda *p: "M"+" L".join(f"{x},{y}" for x,y in p)
G=5  # half of a doorway, line to line
out=[]
def g(id,name,floors,walls):
    out.append(f'<g id="{id}" data-name="{name}">')
    for i,d in enumerate(floors):
        n=sum('id="floor-' in o for o in out)+1
        out.append(f'<path id="floor-{n}" class="rm-f-floor_built" data-layer="floor-L0" d="{d}"/>')
    for wid,d in walls: out.append(f'<path id="{wid}" class="rm-s-wall_built" data-layer="walls" d="{d}"/>')
    out.append('</g>')
def m(p): return [(2048-x,2048-y) for x,y in p]   # half turn round the middle
def mx(p): return [(2048-x,y) for x,y in p]
Z=lambda *p: P(*p)+" Z"
sq=lambda cx,cy:[(cx-29,cy-29),(cx+29,cy-29),(cx+29,cy+29),(cx-29,cy+29)]
# north half; the south half is the same turned by 180 degrees (checked on the traced lines)
north=sq(1024,832); nw=sq(960,896); ne=sq(1088,896); sunk=sq(1024,960); cen=sq(1024,1024)
bend=[(995,820),(948,820),(948,867),(972,867),(972,844),(995,844)]
stair=[(1012,861),(1036,861),(1036,931),(1012,931)]
wbend=[(931,884),(884,884),(884,929),(908,929),(908,908),(931,908)]
wcor=[(884,929),(908,929),(908,963),(884,963)]
great=[(835,963),(957,963),(957,1085),(835,1085)]
link=[(957,1012),(995,1012),(995,1036),(957,1036)]
def half(t,names,ids):
    a,b,c,d,e,f=names
    g(a[0],a[1],[Z(*t(north))],[
      (ids[0],P(*t([(995,827),(995,803),(1053,803),(1053,827)]))),
      (ids[1],P(*t([(1053,837),(1053,861),(1029,861)]))),
      (ids[2],P(*t([(1019,861),(995,861),(995,837)])))])
    g(b[0],b[1],[Z(*t(bend)),Z(*t(mx(bend))),Z(*t(stair)),Z(*t(wbend))],[
      (ids[3],P(*t([(995,820),(948,820),(948,867)]))),(ids[4],P(*t([(972,867),(972,844),(995,844)]))),
      (ids[5],P(*t([(1053,820),(1100,820),(1100,867)]))),(ids[6],P(*t([(1076,867),(1076,844),(1053,844)]))),
      (ids[7],P(*t([(1012,861),(1012,931)]))),(ids[8],P(*t([(1036,861),(1036,931)]))),
      (ids[9],P(*t([(931,884),(884,884),(884,963)]))),(ids[10],P(*t([(931,908),(908,908),(908,963)]))),
      (ids[11],P(*t([(884,929),(891,929)]))),(ids[12],P(*t([(901,929),(908,929)])))])
    g(c[0],c[1],[Z(*t(nw))],[
      (ids[13],P(*t([(955,867),(931,867),(931,891)]))),
      (ids[14],P(*t([(931,901),(931,925),(989,925),(989,867),(965,867)])))])
    g(d[0],d[1],[Z(*t(ne))],[(ids[15],P(*t([(1083,867),(1059,867),(1059,925),(1117,925),(1117,867),(1093,867)])))])
    g(e[0],e[1],[Z(*t(sunk))],[(ids[16],P(*t([(1019,931),(995,931),(995,989),(1053,989),(1053,931),(1029,931)])))])
    g(f[0],f[1],[Z(*t(great)),Z(*t(wcor)),Z(*t(link))],[
      (ids[17],P(*t([(884,963),(835,963),(835,1085),(957,1085),(957,1036),(995,1036)]))),
      (ids[18],P(*t([(908,963),(957,963),(957,1012),(995,1012)])))])
T=lambda s:"wall-t"+s
X=lambda s:"wall-"+s
half(lambda p:p,[("north-hall","North hall"),("north-corridors","North corridors"),("northwest-hall","Northwest hall"),("northeast-hall","Northeast hall"),("sunken-hall","Sunken north hall"),("west-hall","West great hall")],
 [T("778a8"),T("3f48b"),T("c8e65"),T("5936d"),T("22ece"),T("48ff3"),T("e91f5"),T("ce66c"),T("82502"),T("52ee0"),T("c0ca3"),X("1"),X("2"),T("a9434"),T("4646e"),T("47d3e"),T("9af5a"),T("d41ee"),T("86968")])
half(m,[("south-hall","South hall"),("south-corridors","South corridors"),("southeast-hall","Southeast hall"),("southwest-hall","Southwest hall"),("raised-hall","Raised south hall"),("east-hall","East great hall")],
 [T("5d939"),T("030d4"),T("43bba"),T("3db54"),T("e2635"),T("e49aa"),T("ca53b"),T("67543"),T("de060"),T("2853f"),T("39074"),X("3"),X("4"),T("30f5c"),T("4962a"),T("1c618"),T("94db5"),T("b6f02"),T("330dd")])
g("central-hall","Central hall",[Z(*cen)],[(T("25b9f"),P((995,1019),(995,995),(1053,995),(1053,1019))),(T("4541c"),P((1053,1029),(1053,1053),(995,1053),(995,1029)))])
s=open("drawing.svg" if False else "out/drawing.svg").read()
head=s[:s.index("</defs>")+7]
open("out/drawing.svg","w").write(head+"\n"+"\n".join(out)+"\n</svg>\n")
