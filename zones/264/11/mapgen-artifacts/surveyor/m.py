from PIL import Image
im=Image.new('RGB',(1800,1800))
for i in range(6): im.paste(Image.open(f'views/a{i+1}.png').convert('RGB').resize((900,600)),((i%2)*900,(i//2)*600))
im.save('views/m.png')
