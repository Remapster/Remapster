from PIL import Image
im=Image.new('RGB',(1600,1800))
for i,n in enumerate('abcdef'):
  im.paste(Image.open('views/%s.png'%n).convert('RGB').resize((800,600)),(i%2*800,i//2*600))
im.save('views/sheet1.png')
