p='scratch/make.py'
s=open(p).read()
s=s.replace("""            t=i/(cnt-1)
""","""            st=(x1-x0 if axis=='x' else y1-y0)//(cnt-1)
""").replace("round(x0+(x1-x0)*t)","x0+i*st").replace("round(y0+(y1-y0)*t)","y0+i*st")
s=s.replace("stair(NW,746,1018,758,1043,'y',6,NE)","stair(NW,746,1023,758,1043,'y',5,NE)").replace("stair(SW,720,1082,733,1107,'y',6,SE)","stair(SW,720,1087,733,1107,'y',5,SE)")
# drop octagons
a=s.index("def octa("); b=s.index("poly(RW,'stall-west'"); s=s[:a]+s[b:]
# counters: fill inside the walls, open line ending on them
a=s.index("for g,i,ys in ("); b=s.index("poly('hub','hub-counter'")
s=s[:a]+'''def counter(g,i,fill,line):
    poly(g,i+'-top','decorations',fill,'rm-f-paper'); poly(g,i,'decorations',line,'rm-s-decoration',False)
for g,i,ys in ((NW,'northwest',((1037,1045,1),(1075,1067,-1))),(SW,'southwest',((1101,1109,1),(1139,1131,-1)))):
    for k,(w,e,d) in enumerate(ys,1):
        c=e-4*d; q=w+2*d
        fill=[(783,q),(783,e),(802,e),(806,c),(806,q)]; line=[(783,e),(802,e),(806,c),(806,q)]
        counter(g,'counter-%s-%d'%(i,k),fill,line)
        counter(g.replace('west','east'),'counter-%s-%d'%(i.replace('west','east'),k),[(m(x),y) for x,y in fill],[(m(x),y) for x,y in line])
counter(N,'counter-north-1',[(975,847),(981,847),(981,866),(977,870),(975,870)],[(981,847),(981,866),(977,870),(975,870)])
counter(N,'counter-north-2',[(1009,847),(1003,847),(1003,866),(1007,870),(1009,870)],[(1003,847),(1003,866),(1007,870),(1009,870)])
counter('desk-hall','counter-desk',[(999,1240),(999,1230),(1003,1226),(1045,1226),(1049,1230),(1049,1240),(1039,1240),(1039,1233),(1009,1233),(1009,1240)],[(999,1240),(999,1230),(1003,1226),(1045,1226),(1049,1230),(1049,1240)])
'''+s[b:]
open(p,'w').write(s)
