p='out/drawing.svg'; s=open(p).read()
def r(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
r('L958,986 L973,989 L986,986','L958,986 L966,988 L968,993 L968,1006 L972,1008 L976,1006 L976,993 L980,987 L986,986',2)
r('L947,1123 L960,1126 L973,1123','L947,1123 L953,1124 L956,1119 L956,1107 L960,1105 L964,1107 L965,1120 L967,1124 L973,1123',2)
r('M986,782 L986,730','M986,768 L986,730',1)
r('L998,742 L998,782 Z','L998,742 L998,768 Z',1)
r('d="M998,782 L986,782 L986,730','d="M986,768 L986,730',1)
r('d="M998,782 L998,742','d="M998,768 L998,742',1)
r('<g id="north-passage" data-name="North Passage">\n','<g id="north-passage" data-name="North Passage">\n<path id="floor-7" data-layer="context" class="rm-f-floor_built" d="M986,768 L998,768 L998,782 L986,782 Z"/>\n',1)
open(p,'w').write(s)
