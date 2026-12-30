p='out/drawing.svg'
s=open(p).read()
def rep(a,b,n):
    global s
    assert s.count(a)==n,(a,s.count(a)); s=s.replace(a,b)
# shared end point of the H-10 ledge on wall-tfc3ff and the floor's edge
rep('L955,1295 L966,1298','L955,1295 L961,1297 L966,1298',1)
rep('M955,1295 L966,1298','M955,1295 L961,1297 L966,1298',1)
rep('M858,1380 L858,1388 L847,1397 L845,1408 L851,1421 L870,1421 L877,1414 L880,1414 L880,1402 L878,1401 L870,1408 L859,1407 L858,1402 L864,1395 L870,1389 L870,1380 Z',
    'M858,1380 L858,1388 L847,1397 L845,1408 L846,1413 L859,1411 L858,1402 L864,1395 L870,1389 L870,1380 Z',1)
open(p,'w').write(s)
