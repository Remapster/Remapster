from PIL import Image
im=Image.new('RGB',(1800,2040))
for i in range(6): im.paste(Image.open(f'views/v{i+1}.png').convert('RGB'),((i%2)*900,i//2*680))
im.save('scratch/m.png')
