from PIL import Image
im=[Image.open(f'views/{n}.png').convert('RGB').resize((640,480)) for n in ('a1','b1','c1','d1','d2','e1')]
s=Image.new('RGB',(1920,960))
for i,x in enumerate(im): s.paste(x,(i%3*640,i//3*480))
s.save('views/ladders.png')
n=['1050-793-1082-825','1222-923-1254-955','1224-1030-1256-1062']
s=Image.new('RGB',(1764,608))
for i,x in enumerate(n): s.paste(Image.open(f'views/texture-overlay.halls-{x}-x16-ruler.png').convert('RGB'),(i*588,0))
s.save('views/decks.png')
