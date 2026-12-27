from PIL import Image
a=[Image.open('views/'+n).convert('RGB') for n in ('texture-overlay.caves-365-630-425-675-x14-filter-dark.png','r1.png')]
b=Image.open('views/map-330-600-460-830-x5.png').convert('RGB')
im=Image.new('RGB',(1500,1270),'white');im.paste(a[0],(0,0));im.paste(a[1],(0,635));im.paste(b,(850,0));im.save('scratch/q.png')
