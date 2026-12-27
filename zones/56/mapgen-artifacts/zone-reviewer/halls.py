exec(open('scratch/basin.py').read().split('T=[')[0])
T=[(1,1024,800),(1,1024,1050),(1,1030,1250),(2,1060,735),(2,1000,860),(3,1000,1250),(4,928,1376),(5,864,860),(6,745,860),(7,1108,928),(8,738,900),(8,1050,1125),(8,1190,1125),(9,738,1060),(10,925,1435)]
R=32;W=384
out=Image.new('RGB',((W*2+20)*3,(W+26)*5),'white');d=ImageDraw.Draw(out)
for n,(m,x,y) in enumerate(T):
    X=(n%3)*(2*W+20);Y=n//3*(W+26)
    for j,p in enumerate(('map','texture')):
        c[m,p]=c.get((m,p)) or Image.open(sorted(glob.glob(f'maps/{m}/views/{p}*x3.png'))[0]).convert('RGB')
        out.paste(crop(m,p,x,y,R).resize((W,W)),(X+j*(W+4),Y+24))
    d.text((X+4,Y+2),f'map {m} at {x},{y}',fill='black',font_size=18)
out.save('scratch/halls.png')
