from PIL import Image
im=Image.open('gamemap.webp').convert('RGB'); print(im.size)
k=im.size[0]/2048
for n,x,y in [('platform',1080,662),('platform2',1104,664),('platform3',1084,670),('stall h2',1248,842),('stall h3',1273,868),('stall h1',1219,828),('bel w',1366,1040),('bel e',1412,1060),('ag s',931,866),('ag n',928,827),('store',1102,756),('ware',760,740),('heap',1000,630),('321',1250,730),('floor',1050,700),('floor2',1300,1040),('crane',1145,905),('ground',1200,560)]:
    b=im.crop([int((v+2)*k)+d for v,d in((x,-1),(y,-1),(x,2),(y,2))]); p=list(b.getdata()); print(n,[sum(c[i] for c in p)//len(p) for i in range(3)])
