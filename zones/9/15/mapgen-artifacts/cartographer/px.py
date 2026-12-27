from PIL import Image
im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
for n,p in dict(room=(800,730),wcorN=(736,780),wcorMid=(736,870),wcorS=(736,985),wcorE=(790,992),cross=(832,992),ctx=(853,992),ecor=(1312,985),hall=(1024,900),stairW=(917,1000),walk=(1024,1066),sc_end=(704,970),sc_mid=(760,1024),sc_top=(860,864)).items():print(n,im.getpixel((int(p[0]*k),int(p[1]*k))))
