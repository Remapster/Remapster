import re,json
hole=re.search(r'id="floor-1".*?(M903,908.*?Z)',open('drawing.svg').read()).group(1)
out=[]
a=out.append
a(f'<path id="water.spring" data-layer="water" class="rm-f-pond" d="{hole}"/>')
a(f'<path id="water.spring.edge" data-layer="water" class="rm-s-water_edge" d="{hole}"/>')
tents={'north':'776,710 798,717 808,738 796,756 781,763 761,764 749,743 755,721',
'middle':'862,776 886,780 898,800 892,822 871,828 850,821 840,811 842,789',
'west':'742,825 763,837 764,858 756,872 739,885 718,876 710,854 720,832',
'south-east':'1278,928 1299,923 1313,927 1329,941 1326,964 1306,976 1282,971 1271,951',
'east':'1381,907 1394,901 1415,900 1427,921 1421,943 1400,954 1378,947 1368,926'}
for k,p in tents.items(): a(f'<polygon id="tent.{k}" data-layer="landmarks" class="rm-f-building rm-s-building" points="{p}"/>')
mills={'north':('894,850 885,870 869,893','891,835 903,837 901,849 889,847','M896,828 L896,856 M882,842 L910,842'),
'west':('781,924 800,929 818,935','771,915 782,918 779,930 768,927','M775,909 L775,937 M761,923 L789,923')}
for k,(pipe,cab,sail) in mills.items():
  a(f'<polyline id="windmill.{k}.pipe" data-layer="decorations" class="rm-s-decoration" points="{pipe}"/>')
  a(f'<path id="windmill.{k}.sails" data-layer="landmarks" class="rm-s-building" d="{sail}"/>')
  a(f'<polygon id="windmill.{k}" data-layer="landmarks" class="rm-f-paper rm-s-building" points="{cab}"/>')
a('<polygon id="stall.west" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="1337,824 1339,835 1353,832 1352,825"/>')
a('<polygon id="stall.east" data-layer="decorations" class="rm-f-paper rm-s-decoration" points="1397,836 1403,846 1411,840 1405,831"/>')
palms=[(1264,712,1,0),(1291,741,.92,1),(1309,791,1.06,0),(796,868,.94,0),(984,864,.92,1),(944,871,1.05,0),(1435,874,.94,0),
(700,944,1,1),(728,962,.92,0),(1350,988,.94,1),(655,996,1,0),(790,1024,1.05,1),(942,1018,.95,0),(976,1030,1.05,1),(848,1130,1,0),(878,1150,.92,1)]
for i,(x,y,s,m) in enumerate(sorted(palms,key=lambda p:p[1]),1):
  t=f' transform="translate({2*x} 0) scale(-1 1)"' if m else ''
  a(f'<use id="palm-{i}" data-layer="decorations" href="#rm-palm" x="{x-24*s:.0f}" y="{y-50*s:.0f}" width="{48*s:.0f}" height="{52*s:.0f}"{t}/>')
s=open('decor.svg').read()
s=re.sub(r'(<g id="rabao"[^>]*>)\n',lambda m:m[1]+'\n'+'\n'.join(out)+'\n',s)
open('out/decor.svg','w').write(s)
d=json.load(open('out/labels.json'));L=d['labels']=[l for l in d['labels'] if l['type']=='exit']
L[0]['arrow']={'angle':90.0,'gap':70,'length':84}
L[0]['label']={'text':'Western\nAltepa Desert','align':'left','valign':'middle','offset':[36,167],'wrap':320}
L[0]['note']='gamemap: printed at (1203, 1538), in two lines right of the arrow. The way out really ends at x 830, not at x 950 as on the game map, so arrow and label stand there, the label right of the arrow as printed.'
L.append({'id':'water.rabao-spring','type':'water_name','anchor':{'map':[883,1018]},'label':{'text':'Rabao Spring','offset':[0,33],'align':'center','valign':'middle'},'note':'gamemap: printed at (883, 1051)'})
json.dump(d,open('out/labels.json','w'),indent=1)
