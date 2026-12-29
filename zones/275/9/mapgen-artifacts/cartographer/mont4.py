from PIL import Image
o=Image.new('RGB',(1920,960))
for i in range(6): o.paste(Image.open(f'views/s{i+1}.png').convert('RGB').resize((640,480)),(i%3*640,i//3*480))
o.save('scratch/mont4.png')
