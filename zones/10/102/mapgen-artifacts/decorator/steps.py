from PIL import Image
im=Image.open('heightmap.hall.webp'); print(im.size,im.mode)
s=im.size[0]/2048
for x,a,b in((1024,930,1075),(1024,1440,1512)):
    p=None
    for i in range(int(a*s),int(b*s)):
        v=im.getpixel((int(x*s),i))
        if v!=p: print(x,i/s,v)
        p=v
