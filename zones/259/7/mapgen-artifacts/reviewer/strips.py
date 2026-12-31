from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
ns=[(800,960),(928,960),(1056,960),(1184,960),(928,1088),(800,1216),(1184,1216),(1056,1344)]
we=[(736,768),(992,896),(864,1152),(992,1152),(736,1280),(1120,1280)]
for l,ps in(('ns',ns),('we',we)):
  for x,y in ps:
    o=[]
    for s in(-1,1):
      for a in range(-12,13,4):
        p=(x+s*12,y+a) if l=='ns' else (x+a,y+s*12)
        if abs(a)<4: p=(p[0]+(2 if l=='we' else 0),p[1]+(3 if l=='ns' else 0))
        o.append(im.getpixel((p[0]-64,p[1]-64)))
    print(l,x,y,set(o))
