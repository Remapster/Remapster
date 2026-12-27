from PIL import Image
a=[Image.open(f'walkable.floor-L{k}.png').convert('RGB').crop((780,880,1210,1190)).resize((860,620)) for k in (0,1,2)]
o=Image.new('RGB',(1740,1260))
o.paste(a[0],(0,0));o.paste(a[1],(870,0));o.paste(a[2],(0,630));
g=Image.open('gamemap.webp').convert('RGB').crop((195,220,302,297)).resize((860,620));o.paste(g,(870,630))
o.save('scratch/floors.png')
