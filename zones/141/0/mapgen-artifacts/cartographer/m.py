from PIL import Image
o=Image.new('RGB',(2048,1536))
for i in range(4): o.paste(Image.open(f'views/v{i+1}.png').convert('RGB'),((i%2)*1024,(i//2)*768))
o.save('views/v.png')
f=['940-1150-1060-1240','1130-910-1300-1060','940-740-1120-900','1220-730-1390-890']
o=Image.new('RGB',(2520,2240))
for i,n in enumerate(f): o.paste(Image.open(f'views/map-{n}-x7.png').convert('RGB'),((i%2)*1260,(i//2)*1120))
o.save('views/m.png')
