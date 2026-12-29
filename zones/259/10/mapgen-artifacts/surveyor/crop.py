from PIL import Image
ims=[Image.open(f'walkable.floor-L{k}.png').convert('RGBA').crop((680,620,1360,1330)) for k in (0,1)]
o=Image.new('RGBA',(1360,710),'black')
for i,m in enumerate(ims):o.paste(m,(680*i,0),m)
o.save('scratch/floors.png')
