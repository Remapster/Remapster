p='out/drawing.svg';t=open(p).read()
def r(a,b):
    global t
    assert t.count(a)==1,a;t=t.replace(a,b)
r('points="912,1117 930,1100','points="888,1160 882,1146 912,1117 930,1100')
r('944,1122 930,1137"','944,1122 930,1137 914,1152 898,1166 888,1160"')
r('id="floor-4" data-layer="context" class="rm-f-floor_field" data-covered="yes"','id="floor-4" data-layer="floor-L0" class="rm-f-floor_field"')
open(p,'w').write(t)
