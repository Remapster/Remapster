from PIL import Image,ImageDraw
L=[(746,870),(752,874),(758,883),(765,899),(773,909),(779,917),(791,931)]
C=[(832,861),(813,863),(798,867),(789,860),(787,845),(787,832),(750,832),(747,860),(756,880),(762,899),(780,917),(800,928),(818,928),(832,932)]
for o in ('zone','1'):
    im=Image.open(f'views/o{o}.png').convert('RGB');d=ImageDraw.Draw(im)
    f=lambda p:((p[0]-775)*5+640,(p[1]-890)*5+640)
    d.line([f(p) for p in C],fill='yellow',width=3);d.line([f(p) for p in L],fill='red',width=4)
    for x in range(660,900,20): d.text(f((x,763)),str(x),fill='black');d.text(f((648,x+110)),str(x+110),fill='black')
    im.save(f'scratch/ov{o}.png')
