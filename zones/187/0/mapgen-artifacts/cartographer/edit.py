p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
L='" data-layer="walls" class="'
def ln(i,c,d,u=False): return f'<path id="{i}{L}{c}"'+(' data-unreached="1"' if u else '')+f' d="{d}"/>'
W,B,T='rm-s-wall','rm-s-wall_built','rm-s-trail'
# west road
r(ln('wall-t118cc',W,'M462,798 L455,796 L446,784 L417,784 L411,796 L404,812 L384,818 L368,819'),
  ln('wall-t118cc',W,'M462,798 L455,796 L446,784 L417,784 L411,796 L404,812')+'\n'+ln('wall-west-road-n',W,'M404,812 L384,818 L368,819',1))
r(ln('wall-t8a6d4',W,'M368,849 L396,848 L408,841 L420,839 L428,829 L449,826 L455,816 L462,816'),
  ln('wall-west-road-s',W,'M368,849 L396,848 L408,841',1)+'\n'+ln('wall-t8a6d4',W,'M408,841 L420,839 L428,829 L449,826 L455,816 L462,816')+'\n'+ln('wall-west-road-end',W,'M404,812 L408,841'))
# south road
r(' L1328,1775 L1331,1790 L1331,1813"/>',' L1328,1775"/>\n'+ln('wall-south-road-w',W,'M1328,1775 L1331,1790 L1331,1813',1))
r(ln('wall-te2de4',W,'M1359,1813 L1357,1774 L1346,1745 L1335,1735 L1317,1725 L1315,1706 L1307,1700 L1307,1690 L1302,1687'),
  ln('wall-south-road-e',W,'M1359,1813 L1357,1774 L1355,1768',1)+'\n'+ln('wall-te2de4',W,'M1355,1768 L1346,1745 L1335,1735 L1317,1725 L1315,1706 L1307,1700 L1307,1690 L1302,1687')+'\n'+ln('wall-south-road-end',W,'M1328,1775 L1355,1768'))
r('L1359,1813 L1357,1774 L1346,1745 L1335,1735 L1317,1725 L1315,1706 L1307,1700 L1307,1690 L1302,1687 Z','L1359,1813 L1357,1774 L1355,1768 L1346,1745 L1335,1735 L1317,1725 L1315,1706 L1307,1700 L1307,1690 L1302,1687 Z')
# residential gate
r(ln('wall-tbc5ee',B,'M192,1652 L283,1652 L283,1628'),ln('wall-gate-n',B,'M192,1652 L283,1652',1)+'\n'+ln('wall-tbc5ee',B,'M283,1628 L283,1700'))
r(ln('wall-16',B,'M192,1676 L283,1676 L283,1700'),ln('wall-16',B,'M192,1676 L283,1676',1))
# canal passage
r('L999,459 L972,473 L952,471 L974,436 Z','L999,459 L972,473 L984,486 L972,498 L952,471 L974,436 Z')
r('<path id="floor-4" data-layer="context" class="rm-f-paper" data-covered="yes" d="M952,471 L972,498 L984,486 L972,473 Z"/>\n','')
r(ln('wall-2',T,'M1026,389 L974,436 L952,471'),ln('wall-2',T,'M1026,389 L974,436 L952,471 L972,498'))
r(ln('wall-3',T,'M1043,407 L999,459 L972,473'),ln('wall-3',T,'M1043,407 L999,459 L972,473 L984,486')+'\n'+ln('wall-canal-end',T,'M972,498 L984,486'))
open(p,'w').write(s)
