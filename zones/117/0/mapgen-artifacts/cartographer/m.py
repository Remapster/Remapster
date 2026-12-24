from PIL import Image
im=[Image.open(f'views/a{i}.png').convert('RGB').resize((768,576)) for i in (1,2,3,4,5)]
o=Image.new('RGB',(1536,1728))
for i,x in enumerate(im): o.paste(x,((i%2)*768,i//2*576))
o.save('views/a.png')
