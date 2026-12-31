from PIL import Image
o=Image.new('RGB',(1400,1050))
for i in range(4): o.paste(Image.open(f'views/v{i+1}.png').convert('RGB'),(700*(i%2),525*(i//2)))
o.save('views/v.png')
