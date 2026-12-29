from PIL import Image
S=Image.new('RGB',(2560,960))
for i in range(8): S.paste(Image.open(f'scratch/w{i}.png').convert('RGB').resize((640,480)),(i%4*640,i//4*480))
S.save('scratch/w.png')
