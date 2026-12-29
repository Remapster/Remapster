from PIL import Image as I
import sys
a=[I.open(f'views/{t}-cover-165-250-70.png').convert('RGB').resize((800,800)) for t in ('tunnels','ridge-middle','ridge-upper')]
o=I.new('RGB',(2400,800))
for i,x in enumerate(a):o.paste(x,(800*i,0))
o.save('views/ridge3c.png')
