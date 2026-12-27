import pathlib
p=pathlib.Path(__file__).parent/'build.py'; s=p.read_text()
def r(a,b,c=1):
    global s; assert s.count(a)>=c,(a,s.count(a)); s=s.replace(a,b)
r("' '.join(sh(2).split()[::-1])","' '.join(sh(2).split()[:0:-1])")
r("' '.join(sh(1).split()[::-1])","' '.join(sh(1).split()[:0:-1])")
r("for y0,y1 in((730,741),(923,934)): F(a,f'1218,{y0} 1234,{y0} 1234,{y1} 1218,{y1}','context')\n","")
r("1286,1072 1466","1286,1073 1466"); r("1299,1278","1299,1280"); r("1286,1276","1287,1278")
r("1148,1272 1155,1264","1147,1273 1155,1264")
p.write_text(s)
