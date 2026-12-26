p='out/drawing.svg'; s=open(p).read()
def r(a,b,n=1):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
W='data-layer="walls" class="rm-s-wall"'; U=' data-unreached="1"'
# points of the blocks, in floor-1 and in the walls
r('L565,683 L583,684','L565,683 L575,684 L583,684',2)
r('L588,695 L562,692','L588,695 L575,693 L562,692',2)
r('L1150,1358 L1140,1374 L1142,1392','L1150,1358 L1140,1374 L1140,1378 L1142,1392',2)
# north-west cave
far='M510,652 L535,651 L556,652 L563,658 L565,683 L575,684'
r(f'<path id="wall-te125b" {W} d="{far} L583,684',f'<path id="wall-15" {W}{U} d="{far}"/>\n<path id="wall-te125b" {W} d="M575,684 L583,684')
r('L588,695 L575,693 L562,692 L557,688 L556,664 L541,660 L526,660 L510,660"/>',
 f'L588,695 L575,693"/>\n<path id="wall-16" {W}{U} d="M575,693 L562,692 L557,688 L556,664 L541,660 L526,660 L510,660"/>\n<path id="wall-17" {W} d="M575,684 L573,688 L575,693"/>')
r('<path id="floor-2" data-layer="context"','<path id="floor-2" data-layer="context"'+U)
# south-east cave
r('L1140,1374 L1140,1378 L1142,1392 L1140,1408"/>','L1140,1374 L1140,1378"/>')
r('L1132,1376 L1134,1398 L1132,1408"/>','L1132,1376"/>')
r('<path id="floor-3" data-layer="context"',f'<path id="wall-18" {W}{U} d="M1140,1378 L1142,1392 L1140,1408"/>\n<path id="wall-19" {W}{U} d="M1132,1376 L1134,1398 L1132,1408"/>\n<path id="wall-20" {W} d="M1132,1376 L1136,1379 L1140,1378"/>\n<path id="floor-3" data-layer="context"'+U)
# tower gate
B='data-layer="walls" class="rm-s-wall_built"'
r('d="M806,700 L806,759 L792,759"/>',f'd="M806,700 L806,844"/>')
r(f'<path id="wall-14" {B} d="M792,777 L806,777 L806,844"/>',f'<path id="wall-14" {B}{U} d="M806,759 L792,759"/>\n<path id="wall-21" {B}{U} d="M806,777 L792,777"/>')
r('<path id="floor-4" data-layer="context"','<path id="floor-4" data-layer="context"'+U)
open(p,'w').write(s)
