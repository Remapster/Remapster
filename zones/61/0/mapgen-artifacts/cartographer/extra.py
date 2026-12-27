for k,a,t in ((1,'zazalda-south','1069,1138 1070,1146 1072,1154 1073,1163 1073,1170 1082,1170 1092,1168 1102,1174 1103,1190 1105,1201 1111,1202'),
 (2,'zazalda-east','1518,1013 1508,1010 1494,1010 1489,1021 1491,1038 1480,1040 1464,1041 1454,1039 1453,1031'),
 (3,'zazalda-east','1562,755 1556,756 1554,766 1553,772 1555,777 1552,781 1551,786 1544,787'),
 (5,'vozold','408,1101 401,1102 398,1112 398,1120 401,1130 400,1138 412,1138 424,1137 434,1135 434,1127')):
    p=P(t)
    if k<4:
        q=nearest_points(Point(p[0]),nat)[1]; print('ledge',k,p[0],'->',q.x,q.y); p[0]=(q.x,q.y)
    n['ledge']=k-1
    add(a,'walls','rm-s-wall',LineString(p),'ledge')
els['south-islet']=[e.replace(' d="',' data-unreached="1" d="') if ('id="wall-106"' in e or 'id="wall-107"' in e) else e for e in els['south-islet']]
