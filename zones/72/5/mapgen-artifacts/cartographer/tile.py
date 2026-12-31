from PIL import Image
o=Image.new('RGB',(1640,1230))
for i in range(4): o.paste(Image.open(f'views/a{i+1}.png').convert('RGB').resize((820,615)),((i%2)*820,(i//2)*615))
o.save('views/a.png')
