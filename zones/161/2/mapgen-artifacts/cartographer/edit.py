p='scratch/draw.py'; s=open(p).read()
def r(a,b,c=1):
    global s
    assert s.count(a)>=1,a
    s=s.replace(a,b)
# side room shares the hall's wall
r("(1060,886),(1060,890),(1069,890),(1069,915),(1043,915),(1043,890),(1052,890)]","(1060,886),(1069,886),(1069,915),(1043,915),(1043,886)]") if 0 else None
r("ce=[(1052,886),(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1060,886),(1060,890),(1069,890),(1069,915),(1043,915),(1043,890),(1052,890)]",
  "ce=[(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1069,886),(1069,915),(1043,915),(1043,886)]")
r("e=[(1052,886),(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1060,886),(1060,890),(1069,890),(1069,915),(1043,915),(1043,890),(1052,890)]",
  "e=[(1052,886),(947,886),(947,935),(985,935),(985,986),(1098,986),(1098,886),(1060,886)]\nsr=[(1043,886),(1043,915),(1069,915),(1069,886)]")
r("g['east-court']=[line(e,close=True),line(mir(e),close=True)]","g['east-court']=[line(e),line(mir(e)),line(sr),line(mir(sr))]")
# true circles
r("def d(p,close=False): return ","def d(p,close=False):\n    if isinstance(p,str): return p\n    return ")
i=s.index("circ=lambda"); j=s.index("\n",i)
s=s[:i]+"circ=lambda cx,cy:f'M{cx-24},{cy} A24,24 0 1 1 {cx+24},{cy} A24,24 0 1 1 {cx-24},{cy} Z'"+s[j:]
# the way past, side passages as the central one
r("rect(1174,986,1206,998),rect(1152,966,1184,979),rect(1152,1005,1184,1018))]","rect(1174,986,1206,998))]\ng['ways-past']+=[floor([x],'context').replace(' d=',' data-covered=\"no\" d=') for x in (rect(1152,966,1184,979),rect(1152,1005,1184,1018))]")
open(p,'w').write(s)
