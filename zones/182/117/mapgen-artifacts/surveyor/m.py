from PIL import Image
ims=[Image.open(f'views/v/{c}.png').convert('RGB').resize((768,576)) for c in 'ghi']
o=Image.new('RGB',(1536,1152))
for i,m in enumerate(ims): o.paste(m,((i%2)*768,(i//2)*576))
o.save('views/v/all.png')
m=Image.open('views/walls-arena-arena.png').convert('RGB'); print(m.size)
s=m.size[0]/512
m.crop([int(v*s) for v in (165,170,345,400)]).resize((1080,1380)).save('views/v/walls.png')
