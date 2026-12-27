exec(open('scratch/basin.py').read().split('T=[')[0])
T=[(5,1024,1015),(6,900,955),(7,824,1210),(3,1150,960),(9,850,1085),(10,1040,975)]
W=450
out=Image.new('RGB',(W*3+20,(W+24)*2),'white');d=ImageDraw.Draw(out)
for n,(m,x,y) in enumerate(T):
    c[m,'map']=c.get((m,'map')) or Image.open(glob.glob(f'maps/{m}/views/map-*x3.png')[0]).convert('RGB')
    X=n%3*(W+10);Y=n//3*(W+24); out.paste(crop(m,'map',x,y,75),(X,Y+24)); d.text((X,Y+2),f'{m} {x},{y}',fill='black',font_size=18)
    B={5:[(985,981),(1062,1042)],6:[(930,925),(861,983)],7:[(854,1172),(789,1248)],3:[(1188,932)],9:[(870,1054),(805,1116)],10:[(1058,975)]}[m]
    for a,b in B: q=(X+3*(a-x+75),Y+24+3*(b-y+75)); d.ellipse([q[0]-7,q[1]-7,q[0]+7,q[1]+7],fill='blue')
out.save('scratch/chk.png')
