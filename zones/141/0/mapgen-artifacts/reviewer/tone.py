from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('west corridor 16',830,1010),('west yard 20',760,1000),('yard 26 G8',845,1000),('south terrace 44',1080,1212),('south terrace e',1150,1215),('J6 ramp 44',1240,810),('middle 48',1000,1010),('lift terrace 52',1040,860),('upper 60',1110,1000),('top 84',1205,1020),('paper',400,700)]:
    print(n,(x,y),im.getpixel((x-64,y-64)))
