import sys
s=open('scratch/v0.svg').read()
def r(a,b):
    global s
    assert s.count(a)==1,a
    s=s.replace(a,b)
k=sys.argv[1]
W='d="M902,1630 L1147,1630"/>'
if 'A' in k: # floor keeps its ring round the block
    r('L1076,1706 L1076,1630 L1069,1630 L1069,1560 L1076,1560 L1076,1447 L974,1447 L974,1560 L981,1560 L981,1630 L974,1630 L974,1706','L1076,1706 L1076,1630 L974,1630 L974,1706')
    r('L1127,1281 Z"/>','L1127,1281 Z M974,1447 L974,1560 L981,1560 L981,1630 L1069,1630 L1069,1560 L1076,1560 L1076,1447 Z"/>')
if 'B' in k: # pit line's top hidden: pit starts 2 px lower
    r('M974,1630 L1076,1630 L1076,1706','M974,1632 L1076,1632 L1076,1706')
if 'C' in k:
    r('L1017,1560 L1017,1630','L1021,1560 L1021,1630'); r('L1033,1560 L1033,1630','L1029,1560 L1029,1630')
if 'D' in k:
    r('L1017,1560 L1017,1630','L1025,1560 L1025,1630'); r('L1033,1560 L1033,1630','L1025,1560 L1025,1630')
if 'E' in k: s=s.replace('data-layer="context" d="M981','data-layer="context" data-covered="no" d="M981').replace('data-layer="context" d="M1069','data-layer="context" data-covered="no" d="M1069')
open('out/drawing.svg','w').write(s)
if 'S' in k: # middle piece of the wall on its own, clear of the fade
    s=s.replace('d="M902,1630 L1147,1630"/>','d="M902,1630 L981,1630"/>\n<path id="wall-t87139.1" class="rm-s-wall_built" data-layer="walls" d="M981,1630 L1069,1630"/>\n<path id="wall-3" class="rm-s-wall_built" data-layer="walls" d="M1069,1630 L1147,1630"/>')
if 'H' in k: # ways end above the wall's line
    for a in ('L1025,1630 L981,1630','L1025,1630 L1069,1630'): r(a,a.replace('1630','1628'))
open('out/drawing.svg','w').write(s)
for y in ('1632','1633'):
    if y in k:
        r('L1076,1706 L1076,1630 L1069,1630',f'L1076,1706 L1076,{y} L974,{y} L974,1706 L948,1706 L892,1677 L857,1630 L851,1614 L841,1588 L835,1563 L833,1537 L833,1333 L845,1333 L845,1281 L830,1281 L830,1128 L854,1128 L854,875 L986,875 L986,810 L855,810 Z @@')
        import re
        s=re.sub(r' @@.*?L986,810 L855,810 Z','',s,flags=re.S)
        r('L1127,1281 Z"/>','L1127,1281 Z M974,1447 L974,1560 L981,1560 L981,1630 L1069,1630 L1069,1560 L1076,1560 L1076,1447 Z"/>')
        r('M974,1630 L1076,1630 L1076,1706',f'M974,{y} L1076,{y} L1076,1706')
open('out/drawing.svg','w').write(s)
