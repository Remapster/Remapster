from PIL import Image
c=Image.new('RGB',(2080,2330))
for i in range(6): c.paste(Image.open(f'views/a{i+1}.png').convert('RGB'),((i%2)*1040,(i//2)*780))
c.save('scratch/m3.png')
