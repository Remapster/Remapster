s=open('scratch/build.py').read()
s=s.replace("walls=unary_union(lines)","""walls=unary_union(lines)
import subprocess
fl=re.search(r'<path[^>]*id="floor-1"[^>]*>',dr).group(0)
from shapely import symmetric_difference
floor=Polygon()
for sub in re.search(r'\\sd="([^"]+)"',fl).group(1).split('M')[1:]:
    pts=[tuple(map(float,q)) for q in re.findall(r'(-?[\\d.]+)[ ,](-?[\\d.]+)',sub)]
    if len(pts)>2: floor=floor.symmetric_difference(Polygon(pts).buffer(0))""")
s=s.replace("if q.intersects(walls)","if (not b.within(floor) if k=='conifer' else b.intersects(floor)) or q.intersects(walls)")
s=s.replace("('hill',1184,880)]","('hill',1184,880),('hill',930,1050),('hill',972,1070),('hill',1012,1096),('hill',1052,1094),('hill',1090,1062),('hill',1015,1046),('hill',1055,1040),('hill',850,1235),('hill',888,1235),('hill',835,1278),('hill',874,1284),('hill',916,1280)]")
s=s.replace("('mountain',878,1288),","").replace("('mountain',970,1064),('mountain',1100,1066),","").replace("n<=13","n<=11")
s=s.replace("0,'decorations',26)","0,'decorations',34)")
open('scratch/build.py','w').write(s)
