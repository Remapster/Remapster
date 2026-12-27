from PIL import Image
o=Image.new('RGB',(1600,840))
for i in range(15): o.paste(Image.open(f'views/p-{i}.png').convert('RGB'),(i%5*320,i//5*280))
o.save('views/pillars.png')
