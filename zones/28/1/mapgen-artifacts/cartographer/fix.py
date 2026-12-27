s=open('scratch/draw.py').read()
for a,b in {'floor-west':'floor-1','context-coast':'floor-2','floor-north-end':'floor-3','floor-chamber':'floor-4','floor-south-door':'floor-5','wall-south-door-w':'wall-1','floor-halls':'floor-6','context-map2-north':'floor-7','context-map2-south':'floor-8','wall-between-ne':'wall-2','floor-northeast-end':'floor-9','floor-southeast-end':'floor-10'}.items(): s=s.replace("'"+a+"'","'"+b+"'")
s=s.replace(',1120 L742,1120 L736,1126',',1118 L742,1118 L736,1124').replace('L736,1126 Z','L736,1124 Z').replace('M742,1120 L794,1120 L800,1126','M742,1118 L794,1118 L800,1124').replace('L800,1126 L794,1120 L776,1120','L800,1124 L794,1118 L776,1118').replace('781,1120','781,1118').replace('755,1120','755,1118')
open('scratch/draw.py','w').write(s)
