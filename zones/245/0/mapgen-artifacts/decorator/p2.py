s=open('scratch/lab.py').read()
R=[('(1112,846),"Holy',"(1100,793),\"Holy"),('(949,661)','(968,661)'),
('(1022,866),"Chamber','(1040,868),"Chamber'),('(930,794)','(966,794)'),
('(1240,873),"Neptune\'s\\nSpire Inn",(1416,900),"left",(1290,900)','(1250,846),"Neptune\'s\\nSpire Inn",(1416,872),"left",(1310,872)'),
('"Tenshodo H.Q."','"Tenshodo HQ"'),
('(1088,1132)','(1064,1118)'),('(1212,1256)','(1202,1256)'),
('(1050,1108)','(1036,1118)'),('(1252,1310)','(1228,1310)'),
('(1044,1222)','(1006,1217)'),('(1252,1430)','(1219,1430)'),
('(1049,1614),"left",(1010,1614)','(1049,1580),"left",(1017,1580)')]
for a,b in R:
    assert a in s,a; s=s.replace(a,b)
s=s.replace('json.dump({"units"','''def E(i,a,ang,gap,L,at,al):
    e=ex[i]; e["anchor"]={"map":list(a)}; e["arrow"]={"angle":ang,"gap":gap,"length":L}
    e["label"].update(offset=[round(at[0]-a[0],1),round(at[1]-a[1],1)],align=al,valign="middle")
E("z6t0",(758.2,1474.2),120,108,80,(640,1664),"right")
E("z6t2",(1100,592),225,74,66,(955,501),"right")
E("z6t4",(1354,738),15,45,70,(1486,772),"left")
E("zmru",(1292.6,548.6),300,20,80,(1342,384),"left")
json.dump({"units"''')
open('scratch/lab.py','w').write(s)
