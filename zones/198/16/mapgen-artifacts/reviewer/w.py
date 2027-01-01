import subprocess,math
from PIL import Image,ImageDraw
L=[(1161,895),(1189,1031),(1143,1059),(1166,1070),(1102,1079),(1126,1089),(1339,1025),(1308,1116),(1371,1025),(1406,1032)]
U=[(1141,891),(1202,1013),(1358,1038),(1151,1034),(1147,1093),(1394,1012),(1220,1026)]
dirs={0:(0,1),90:(-1,0),180:(0,-1),270:(1,0)}
def near(x,y,ux,uy): # clear of other pillars on the sight line
    for a,b in L+U:
        if (a,b)==(x,y): continue
        t=(a-x)*ux+(b-y)*uy; s=abs((a-x)*uy-(b-y)*ux)
        if -2<t<26 and s<9: return True
    return False
D=20; S=420
im=Image.new('RGB',(S*5,S*4));d=ImageDraw.Draw(im)
for i,(x,y) in enumerate(L+U):
    for yaw,(ux,uy) in dirs.items():
        if near(x,y,ux,uy): continue
        f=f'views/w{i}.png'
        r=subprocess.run(['./mg','view','198/16','--at',f'{x+ux*D},{y+uy*D}','--yaw',str(yaw),'--height','-18.5','--pitch','5','--fov','70','--size','840x840','--out',f],capture_output=True,text=True)
        if r.returncode==0: break
    else: print('none',x,y); continue
    X,Y=(i%5)*S,(i//5)*S
    im.paste(Image.open(f).convert('RGB').resize((S,S)),(X,Y))
    w=10/(2*D*math.tan(math.radians(35)))*S
    d.line([X+S/2-w/2,Y+S-8,X+S/2+w/2,Y+S-8],fill='cyan',width=4)
    d.text((X+4,Y+4),f"{'drawn' if i<10 else 'NOT drawn'} {x},{y} yaw {yaw}; bar = 10 px",fill='yellow')
im.save('views/w.png')
