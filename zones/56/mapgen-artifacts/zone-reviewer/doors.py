exec(open('scratch/basin.py').read().split('T=[')[0])
T=[]
for m in range(1,11):
    for l in open(f'maps/{m}/doors.md'):
        q=re.match(r'\| (_\w+) \| \((\d+), (\d+)\) \| 5.0',l)
        if q:T.append((m,int(q[2]),int(q[3]),q[1]))
print(T)
R=32;W=300
out=Image.new('RGB',((W*2+20)*3,(W+26)*((len(T)+2)//3)),'white');d=ImageDraw.Draw(out)
for n,(m,x,y,i) in enumerate(T):
    X=(n%3)*(2*W+20);Y=n//3*(W+26)
    for j,p in enumerate(('map','texture')):
        c[m,p]=c.get((m,p)) or Image.open(sorted(glob.glob(f'maps/{m}/views/{p}*x3.png'))[0]).convert('RGB')
        out.paste(crop(m,p,x,y,R).resize((W,W)),(X+j*(W+4),Y+24))
    d.text((X+4,Y+2),f'map {m} {i} at {x},{y}',fill='black',font_size=18)
out.save('scratch/doors.png')
