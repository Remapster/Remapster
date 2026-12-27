from PIL import Image
im=Image.open('views/map-1216-576-1344-832-x6.png').convert('RGB')
for n,x,y in [('paper',1240,600),('chamber',1295,680),('anteroom',1312,714),('neck',1312,728),('t735',1312,735),('t750',1312,750),('t750edge',1308,750),('t775',1312,775),('t790',1309,790),('t800',1290,802),('t800w',1265,802),('machine',1312,672)]:
    print(n,x,y,'#%02x%02x%02x'%im.getpixel(((x-1216)*6+3,(y-576)*6+3)))
