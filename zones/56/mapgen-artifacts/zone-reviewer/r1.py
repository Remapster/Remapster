exec(open('scratch/basin.py').read().split('T=[')[0])
T=[(3,880,1024),(3,1150,960),(4,1090,1024),(5,1024,1024),(6,900,945),(6,1010,1024),(7,824,1225),(7,1144,1152),(8,896,1010),(9,840,1070),(9,900,1150),(9,1216,930),(10,1085,1010),(10,940,1213),(10,1088,930),(8,896,1120),(8,1120,1115),(2,1056,1095)]
R=80;W=480
out=Image.new('RGB',(W*4+30,(W+26)*5),'white');d=ImageDraw.Draw(out)
for i,(m,x,y) in enumerate(T):
    c[m,'map']=c.get((m,'map')) or Image.open(glob.glob(f'maps/{m}/views/map-*x3.png')[0]).convert('RGB')
    X=i%4*(W+10);Y=i//4*(W+26); out.paste(crop(m,'map',x,y,R),(X,Y+24)); d.text((X+4,Y+2),f'map {m} at {x},{y}',fill='black',font_size=18)
out.save('scratch/r1.png')
