from PIL import Image
im=Image.open('views/gamemap-64-64-1984-1984-x1.png').convert('RGB')
for n,b in dict(stable=(1115,1385,1145,1395),stable2=(1094,1400,1104,1412),stallw=(1060,1122,1068,1132),stalle=(1238,1122,1246,1132),st3=(918,1084,924,1090),st4=(944,1110,950,1116),st5=(1360,1110,1366,1116),st6=(1384,1084,1390,1090),strip1=(530,980,538,986),strip2=(550,1000,560,1008),strip3=(582,1028,588,1034),floor=(1140,1130,1170,1160),paper=(1300,1000,1320,1030),house=(560,1060,572,1080),monument=(1530,802,1542,812),auction=(1060,1230,1120,1280),block=(1520,900,1580,980)).items():
    c=im.crop([v-64 for v in b]).resize((1,1),Image.BOX).getpixel((0,0)); print(n,c,'r-b',c[0]-c[2])
