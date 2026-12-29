import subprocess,sys
from lib import *
sys.path.insert(0,'scratch')
from pan import panel
def top(x,y,dh=9,fov=100,S=440):
    b=(x-3,y-3,x+3,y+3);g=np.nanpercentile(H('L0',b),10) if np.isfinite(H('L0',b)).any() else -20
    o=f'scratch/t_{int(x)}_{int(y)}.png'
    subprocess.run(['./mg','view','215','0','--at',f'{x},{y}','--yaw','0','--pitch','-90','--height',f'{g+dh}','--fov',str(fov),'--size',f'{S}x{S}','--out',o],capture_output=True)
    I=Image.open(o).convert('RGB');ImageDraw.Draw(I).text((4,4),f'{x},{y}',fill=(255,255,0));return I
def both(pts,out,cols=4,r=None,dh=9,fov=100):
    # half width in px of the ground seen: dh*tan(50)*0.8
    r=dh*np.tan(np.radians(fov/2))*.8
    S=440;W=Image.new('RGB',(S*cols+10,(2*S+10)*((len(pts)+cols-1)//cols)))
    for i,(x,y) in enumerate(pts):
        b=(x-r,y-r,x+r,y+r);b=tuple(round(v*4)/4 for v in b)
        P=panel(b,32).resize((S,S));T=top(x,y,dh,fov,S)
        W.paste(T,(i%cols*S,i//cols*(2*S+10)));W.paste(P,(i%cols*S,i//cols*(2*S+10)+S))
    W.save(out)
if __name__=='__main__':
    both([(1247,1109),(1252,1212),(1436,1224),(1407,1282),(1390,1227),(1341,991),(1404,1180),(1207,1145)],'views/l1.png')
    both([(1228,1056),(1472,1054),(1390,1174),(1228,1222),(1262,976),(1402,1019),(1373,1166),(1304,1279)],'views/l2.png')
    both([(637,1025),(706,1087),(783,1100),(756,819),(743,1065),(732,1013),(764,824),(757,894)],'views/l3.png')
