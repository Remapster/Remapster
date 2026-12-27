p='scratch/labels.py';s=open(p).read()
def r(a,b):
    global s
    assert a in s,a
    s=s.replace(a,b)
r("arrow=dict(angle=0,gap=26,length=80),offset=[122,10]","arrow=dict(angle=-30,gap=30,length=108),offset=[136,-96]")
r("ex('z1g4',leader","ex('z1g4',anchor=[880,925],leader")
r("offset=[-218,-16]","offset=[-202,-29]")
r("offset=[-160,0]","offset=[-170,0]")
r("offset=[168,-206]","offset=[168,-91]"); r("points=[[142,-184]]","points=[[91,-91]]")
r("wrapped as there'),\n dict(id='region","wrapped as there; moved down to keep both lines between two grid lines'),\n dict(id='region")
r("type='region',anchor","type='door',anchor"); r("offset=[0,0],align='center'","offset=[-6,-1],align='center'")
r("further east in the data'","further east in the data; next smaller type, as the land is narrow there'")
open(p,'w').write(s)
