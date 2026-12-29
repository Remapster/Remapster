t=open('scratch/coast.py').read()
t=t.replace("for ring in [g.exterior,*g.interiors]:\n        if Polygon(ring).area<150 and ring is not g.exterior:","for k,ring in enumerate([g.exterior,*g.interiors]):\n        if k and Polygon(ring).area<150:").replace("g.area<60","g.area<45")
open('scratch/coast.py','w').write(t)
p=open('scratch/pts.py').read()
p=p.replace("[(1602,343),(1745,343),(1745,440),(1660,440),(1602,436)]","[(1624,343),(1766,343),(1766,356),(1752,370),(1756,396),(1745,404),(1745,440),(1660,440),(1602,436),(1603,364)]")
p+="""
ADD+=[[(1375,376),(1390,371),(1392,386),(1376,389)],[(1752,366),(1762,356),(1775,358),(1784,400),(1765,402),(1756,395)],
[(1858,396),(1905,398),(1890,430),(1922,451),(1930,470),(1928,500),(1870,500),(1872,482),(1880,470),(1865,450),(1862,432),(1872,425),(1864,405)]]
"""
open('scratch/pts.py','w').write(p)
