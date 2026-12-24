s=open('scratch/make.py').read()
def r(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r(",(1120,822),(1132,823)]",",(1119,822),(1124,822)]")
r("line=LS([*pre,*follow(L,v,1.0),*join])","line=LS(tie([*pre,*follow(L,v,1.0),*join]) if v[0]!=v[-1] else follow(L,v,1.0))")
i=s.index("fol(52,(809,1087)"); j=s.index("fol(52,(809,1311)")
s=s[:i]+"""k1=follow(52,[(809,1087),(820,1076),(845,1076)],1.0); k2=follow(52,[(873,1115),(877,1150),(870,1175),(830,1174),(809,1153)],1.0)
e_=min(F.exterior.coords,key=lambda c:math.dist(c,(856,1080))); print('meets',e_)
far(*k1,(851,1078),e_,(852,1087),(849,1093),(848,1098),(852,1106),(858,1109),(866,1110),*k2)
"""+s[j:]
r("[(746,857),(751,861),(757,861),","[(750,862),(757,861),")
r("[(748,854),(754,854),(758,851),(761,854)]","NORTH")
r("def led(","NORTH=[(748,852),(754,854),(758,851),(762,853),(774,854)]\ndef led(")
r("main=F.difference(allt).difference(allc)","""way=Polygon([(759,840),(795,840),(795,860),(774,854),(762,853),(759,852)])
CTX['uleguerand']=way
allc=unary_union(list(CTX.values()))
main=F.difference(allt).difference(allc)""")
r("allt.buffer(0),allc,","allt.buffer(0),allc.buffer(.6),")
open('scratch/make.py','w').write(s)
