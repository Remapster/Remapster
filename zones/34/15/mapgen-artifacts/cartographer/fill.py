from PIL import Image
im=Image.open('preview/map.png').convert('RGB');s=im.width/2048
for n,x,y in(('H-5',1024,576),('D-8',512,960),('L-8',1536,960),('F-12',768,1536),('J-12',1280,1536)):
    print(n,'opening',im.getpixel((int((x+5)*s),int((y+5)*s))),'land outside',im.getpixel((int(300*s),int(500*s))))
