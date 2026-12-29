from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,p in dict(main_room=(1210,1035),hall=(960,1160),ramp_top=(1095,1088),dip=(1052,960),tunnelE=(1248,1080),bend=(1275,1119),end=(1308,1098),passage=(1312,1085),westroom=(930,995)).items():
    print(n,p,im.getpixel((p[0]-64,p[1]-64)))
