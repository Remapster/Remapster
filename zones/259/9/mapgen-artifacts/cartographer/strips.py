# measures, at each of the 15 crossings, how far the ground shows beside the way (texture, L0)
from PIL import Image
im=Image.open('views/texture.L0-630-690-1400-1470-x1.png').convert('RGB')
g=lambda x,y: sum(im.getpixel((x-630,y-690)))<600
NS=[(704,832),(832,960),(960,960),(1216,960),(1216,1088),(832,1216),(1088,1216),(1216,1216),(960,1344)]
EW=[(768,768),(1024,768),(1280,768),(896,1280),(1024,1280),(1280,1280)]
def run(f):
    n=10
    while n<40 and f(n): n+=1
    return n
for k,L in (('NS',NS),('EW',EW)):
  for x,y in L:
    r=[]
    for s in (-1,1):
      # t along the way, d away from its middle
      ext=[run((lambda d,t=t:g(x+s*d,y+t)) if k=='NS' else (lambda d,t=t:g(x+t,y+s*d))) for t in range(-12,12)]
      r.append(ext)
    print(k,(x,y),*r,sep='\n   ')
