s=open('scratch/build.py').read()
s=s.replace("# ponds\n","""add('northern-field','<path id="coast" data-layer="decorations" class="rm-s-detail" d="%s"/>'%' '.join(d(g.coords) for g in LineString(coast).intersection(box(64,64,1984,1984)).difference(unary_union([box(1071,470,1108,490),box(1410,500,1450,520),box(1496,606,1512,640)])).geoms))
# ponds
""",1)
s=s.replace("b=box(x+dx-ax,y+dy-ay,x+dx-ax+w,y+dy-ay+h);q=b.buffer(m)","b=Polygon([(x+dx-ax+u,y+dy-ay+v) for u,v in SH[k]]);q=b.buffer(m)")
s=s.replace("def st(","""SH={'conifer':[(16,2),(27,31),(30,41),(17,55),(15,55),(2,41),(5,31)],
'mountain':[(2,78),(24,36),(32,46),(58,8),(80,40),(92,24),(118,78)],'hill':[(3,32),(17.6,3),(33,31)]}
def st(""",1)
s=s.replace("(b.buffer(1).intersects(band))","b.intersects(band)")
s=s.replace("boxes.append(best[3].buffer(-gap))","boxes.append(best[3].buffer(3))").replace("k,x,y,2,8,'decorations',24","k,x,y,4,0,'decorations',30")
open('scratch/build.py','w').write(s)
