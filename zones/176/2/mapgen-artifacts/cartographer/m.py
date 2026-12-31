from PIL import Image
s=Image.new('RGB',(2100,1120))
for i in range(6): s.paste(Image.open(f'views/p{i+1}.png'),(i%3*700,i//3*560))
s.save('scratch/m.png')
