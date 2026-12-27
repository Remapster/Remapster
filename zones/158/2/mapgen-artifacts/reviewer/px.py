from PIL import Image
im=Image.open('views/map-1150-766-1284-896-x7.png').convert('RGB')
for n,(x,y) in {'foot-floor':(1172,838),'stairW':(1174,827),'N':(1207,790),'NE':(1243,800),'E':(1256,835),'SE':(1244,858),'end':(1220,872),'cliff foot':(1212,872),'well mid':(1210,832)}.items():
    X=int((x-1150)*7);Y=int((y-766)*7)
    from collections import Counter
    c=Counter(im.getpixel((X+i,Y+j)) for i in range(-10,11) for j in range(-10,11))
    print(n,(x,y),['#%02x%02x%02x %d'%(*k,v) for k,v in c.most_common(2)])
