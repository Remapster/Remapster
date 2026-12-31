from PIL import Image
im=Image.open('views/map-576-576-1472-1472-x2.png').convert('RGB')
def m(x,y):
    b=im.crop([(x-3-576)*2,(y-3-576)*2,(x+3-576)*2,(y+3-576)*2]); p=list(b.getdata()); return tuple(round(sum(c[i] for c in p)/len(p)) for i in range(3))
for n,x,y in [('N side',1000,842),('W side',846,1000),('E side',1200,1050),('S side',1000,1200),('NW',852,850),('NW2',860,860),('NW3',880,880),('NE',1196,850),('SW',852,1194),('SE',1194,1192),('N +20',1000,860),('N +50',1000,890),('mid',1000,1000)]: print(n,(x,y),m(x,y))
