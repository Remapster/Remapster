# mock-up: the sand patches in the natural floor colour (#c3a57a), traced by eye from the texture
from PIL import Image, ImageDraw
im=Image.open('views/map-448-448-1088-960-x2.png').convert('RGB')
f=lambda P:[((x-448)*2,(y-448)*2) for x,y in P]
m=Image.new('L',im.size,0);d=ImageDraw.Draw(m)
d.polygon(f([(576,752),(595,732),(618,721),(638,729),(648,745),(660,770),(647,785),(646,802),(638,818),(630,832),(618,826),(604,806),(590,790)]),fill=255)
d.polygon(f([(804,728),(818,714),(838,716),(860,734),(866,732),(840,775),(826,782),(806,772),(802,750)]),fill=255)
base=(0xc9,0xb4,0x9a);px=im.load();mp=m.load()
for y in range(im.height):
  for x in range(im.width):
    if mp[x,y] and max(abs(a-b) for a,b in zip(px[x,y],base))<9: px[x,y]=(0xc3,0xa5,0x7a)
im.save('views/mock.png')
