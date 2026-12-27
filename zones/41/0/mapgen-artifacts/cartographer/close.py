import re,json
p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def drop(i):
    global s
    s,n=re.subn(r'<path id="%s"[^>]*/>\n'%i,'',s); assert n==1,i
for i in ('wall-15','wall-18','floor-4','wall-14'): drop(i)
r('M510,652 L535,651 L556,652 L563,658 L565,683 L575,684','M575,684')
r('L575,693 L562,692 L557,688 L556,664 L541,660 L526,660 L510,660 L476,660 L460,656 L462,650 L494,653 Z','L575,693 L573,688 Z')
r('L1140,1378 L1142,1392 L1140,1408 L1138,1427 L1131,1427 L1130,1418 L1132,1408 L1134,1398 L1132,1376','L1140,1378 L1136,1379 L1132,1376')
open(p,'w').write(s)
