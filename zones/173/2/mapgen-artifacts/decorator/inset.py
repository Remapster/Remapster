import subprocess,sys
from shapely.geometry import Polygon
P={"pit-north":[(1701,900),(1697,918),(1701,931),(1708,941),(1717,949),(1725,953),(1732,953),(1734,947),(1733,917),(1730,900)],
"pit-south":[(1716,1002),(1717,982),(1715,971),(1722,967),(1731,967),(1738,970),(1745,981),(1744,990),(1740,1002),(1730,1005)]}
for k,p in P.items():
    q=Polygon(p).buffer(-1.1,join_style=2)
    print(k+"|d=M"+" L".join(f"{x:.1f},{y:.1f}" for x,y in list(q.exterior.coords)[:-1])+" Z")
