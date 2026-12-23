import re
s=open('scratch/draw.py').read()
s=s.replace("965,1011 941,1015 913,1025 899,1030","965,1011 946,1014 938,1014 930,1010 922,1012 915,1018 913,1024 899,1030")
for a,b in [('wall-t67aab-','wall-t67aab.'),('wall-tafaa7-','wall-tafaa7.'),('wall-t99314-','wall-t99314.'),("'wall-ne-1'","'wall-1'"),("f'wall-pool-{k}-{n+1}'+('' if m==0 else f'-{m+1}')","f'wall-{wh[0]+1}'"),('ledge-pit-','ledge-'),("i.replace('ctx','floor-ctx')","i")]:
    assert a in s,a; s=s.replace(a,b)
for n,k in enumerate(['ctx-south-west','ctx-south-middle','ctx-south-east','ctx-east']): s=s.replace(k,f'floor-{n+3}')
s=s.replace("wall('ledge-4',pits[3][:7])]","wall('ledge-4',pits[3][:7]),wall('ledge-5',P('1326,1055 1321,1050 1325,1042 1333,1043 1338,1038 1346,1038 1352,1042 1357,1037 1370,1037 1378,1039 1383,1044 1378,1050')),wall('ledge-6',P('1377,995 1374,1001 1381,1006 1387,1005 1393,1011 1401,1011 1409,1006'))]")
open('scratch/draw.py','w').write(s)
