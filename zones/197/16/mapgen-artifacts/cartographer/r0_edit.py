p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# shared points where the new ledges meet the walls (floor and wall alike)
r("L929,787 L921,809","L929,787 L923,803 L921,809",2)
r("L1047,1113 L1015,1116","L1053,1115 L1047,1113 L1015,1116",2)
# the hole
r("L647,934 L641,927 L619,923\"/>","L647,934 L641,927 L619,923 L611,922\"/>")
r('data-layer="walls" d="M619,923 L611,922 L600,907 L591,906"','data-layer="walls" data-unreached="1" d="M611,922 L600,907 L591,906"')
r('id="wall-t55227" class="rm-s-wall" data-layer="walls"','id="wall-t55227" class="rm-s-wall" data-layer="walls" data-unreached="1"')
def add(g,l):
    global s
    i=s.index('<g id="%s"'%g); j=s.index('</g>',i); s=s[:j]+l+'\n'+s[j:]
L='<path id="%s" class="rm-s-wall" data-layer="walls" d="%s"/>'
add("northwest-chamber",L%("ledge-5","M923,803 L930,804 L936,806"))
add("western-round-chamber",L%("ledge-6","M857,1115 L865,1116 L871,1113"))
add("south-tunnels",L%("ledge-7","M1053,1115 L1052,1121 L1048,1129"))
open(p,'w').write(s)
