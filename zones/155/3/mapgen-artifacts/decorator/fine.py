from PIL import Image
im=Image.open('heightmap.keep.webp')
h=lambda x,y: im.getpixel((x,y))[0]
print('new N high, raw levels per half px',[h(2240,y) for y in range(1612,1668)])
print('new N low',[h(x,1600) for x in range(2172,2230)])
print('new E high',[h(x,2368) for x in range(2432,2490)])
print('new S high',[h(1728,y) for y in range(2556,2616)])
print('west mid (approved)',[h(1728,y) for y in range(1868,1976)])
print('west low (approved)',[h(x,1984) for x in range(1736,1796)])
