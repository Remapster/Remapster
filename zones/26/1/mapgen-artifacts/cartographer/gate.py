p='out/drawing.svg'; s=open(p).read()
def r(a,b):
    global s
    assert s.count(a)==1,a; s=s.replace(a,b)
r('points="912,1117 930,1100 939,1094 942,1080','points="939,1094 942,1080')
r('966,1106 954,1108 944,1122 930,1137"/>','966,1106 954,1108"/>')
r('<g id="west-way" data-name="West Way">\n','''<g id="west-way" data-name="West Way">
<polyline id="wall-22" data-layer="walls" class="rm-s-wall_built" points="939,1094 954,1108"/>
<polyline id="wall-23" data-layer="walls" class="rm-s-wall" data-unreached="1" points="939,1094 930,1100 912,1117"/>
<polyline id="wall-24" data-layer="walls" class="rm-s-wall" data-unreached="1" points="954,1108 944,1122 930,1137"/>
''')
open(p,'w').write(s)
