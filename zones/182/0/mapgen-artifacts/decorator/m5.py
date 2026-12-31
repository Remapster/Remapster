from PIL import Image
c=Image.new('RGB',(2120,1410))
for i in range(6): c.paste(Image.open(f'views/c{i+1}.png').convert('RGB'),((i%3)*710,(i//3)*710))
c.save('scratch/m5.png')
