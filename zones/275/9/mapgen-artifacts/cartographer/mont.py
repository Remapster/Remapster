from PIL import Image
o=Image.new('RGB',(1920,1440))
for i in range(9): o.paste(Image.open(f'views/p{i+1}.png').convert('RGB').resize((640,480)),(i%3*640,i//3*480))
o.save('scratch/mont.png')
