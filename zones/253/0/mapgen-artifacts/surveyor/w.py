from PIL import Image as I
a=I.open('views/walls-all-tunnels.png').convert('RGB');b=I.open('views/walls-all-surface.png').convert('RGB');s=a.size[0]/1268
c=lambda im,u0,v0,u1,v1:im.crop([int((34+x*1200/512)*s) for x in(u0,v0,u1,v1)]).resize((900,900),I.LANCZOS)
o=I.new('RGB',(1800,900));o.paste(c(a,165,250,235,320),(0,0));o.paste(c(a,315,150,385,220),(900,0));o.save('views/wt.png')
print(a.size)
