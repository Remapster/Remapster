import sys
from PIL import Image,ImageDraw
n=sys.argv[2:];o=Image.new('RGB',(2100,530*((len(n)+2)//3)))
for i,x in enumerate(n):
  m=Image.open(f'views/{x}.png').convert('RGB').resize((700,525));ImageDraw.Draw(m).text((8,40),x,fill='red');o.paste(m,(700*(i%3),530*(i//3)))
o.save(sys.argv[1])
