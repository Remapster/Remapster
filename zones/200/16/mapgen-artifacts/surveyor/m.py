from PIL import Image
s=Image.new('RGB',(2048,1536))
for i,n in enumerate('abcd'):
  s.paste(Image.open(f'views/{n}.png').convert('RGB').resize((1024,768)),(i%2*1024,i//2*768))
s.save('scratch/abcd.png')
