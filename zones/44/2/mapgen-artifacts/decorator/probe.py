from PIL import Image
im=Image.open('preview/map.png').convert('RGB');k=im.width/2048
for n,p in dict(Nw1=(965,748),Nw2=(976,775),Nmid=(1024,748),Ne=(1086,750),Ne2=(1072,768),Nin=(1024,800),Wn=(668,1168),Ws=(668,1203),Wn2=(690,1120),Ws2=(692,1245),Win=(760,1180)).items():
    print(n,im.getpixel((round(p[0]*k),round(p[1]*k))),end=' ')
print()
