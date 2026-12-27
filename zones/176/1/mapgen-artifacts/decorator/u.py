from PIL import Image
v='views/map-'
im=Image.new('RGB',(1700,1690),'white')
for n,p in (('1490-1200-1770-1480',(0,0)),('1670-1690-1810-1830',(1130,0)),('680-750-820-890',(1130,570)),('330-600-460-830',(0,1130))):
    a=Image.open(v+n+'-x4.png').convert('RGB')
    if n[:3]=='330': a=a.crop((0,360,520,920))
    im.paste(a,p)
im.save('scratch/u.png')
