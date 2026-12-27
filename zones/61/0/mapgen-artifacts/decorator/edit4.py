import json
t=open('scratch/build.py').read()
t=t.replace("890,510 830,560 750,620',.2,0","890,510 858,545',.2,0")
t=t.replace("arrow='<path","""def dec_arrow(i,a,b,long,wide,notch):
    n=math.dist(a,b); ux,uy=(b[0]-a[0])/n,(b[1]-a[1])/n
    at=lambda k,s:'%.1f,%.1f'%(b[0]-ux*k-uy*s,b[1]-uy*k+ux*s)
    q=[at(n,-1),at(long-notch,-1),at(long,-wide/2),at(0,0),at(long,wide/2),at(long-notch,1),at(n,1)]
    return '<path id="%s" class="rm-f-label" data-layer="decorations" d="M%s Z"/>'%(i,' L'.join(q))
hut=lambda n,x,y:'<circle id="hut-%d" class="rm-f-paper rm-s-building" data-layer="landmarks" cx="%d" cy="%d" r="4.5"/>'%(n,x,y)
arrow='<path""",1)
t=t.replace("small+[arrow],","small+[arrow,dec_arrow('exit-arrow.z1pi',(507,938),(519,974),17,12,5),hut(6,480,1118),hut(7,446,782)],'zazalda-east':[hut(1,1534,766),hut(2,1375,928),hut(3,1475,1029)],'zazalda-south':[hut(4,1089,1153)],").replace("'zazalda-west':big","'zazalda-west':big+[hut(5,1032,891)]")
assert "exit-arrow.z1pi" in t and "hut(5" in t
open('scratch/build.py','w').write(t)
s=open('scratch/labels.py').read()
s=s.replace("((633,1170),(652,1226)","((568,1201),(622,1232)").replace("((922,757),(966,757),(1120,752))","((922,757),(957,757),(1104,752))").replace("[1326,738]","[1302,738]")
open('scratch/labels.py','w').write(s)
