import subprocess,glob,os
from PIL import Image,ImageDraw
P=[("D8",551,1022),("G10",858,1288),("E10",665,1341),("I11",1177,1352),("K10",1433,1276),("L11",1574,1353),("K7",1369,840),("G7",864,838),("E6",612,778),("E12",664,1481),("K7e",1433,957),("K5",1433,700)]
W=[]
for n,x,y in P:
    b=(x-48,y-48,x+48,y+48)
    subprocess.run(["./xi","crop","266","0",f"{b[0]},{b[1]}",f"{b[2]},{b[3]}","--zoom","5","--maps","map,height-overlay","--out",f"views/{n}"],check=True,capture_output=True)
    f=sorted(glob.glob(f"views/{n}/map-*.png"))+sorted(glob.glob(f"views/{n}/height*.png"))
    W.append((n,f))
for k in (0,1):
    s=Image.new("RGB",(4*490,3*490))
    for i,(n,f) in enumerate(W[k*6:k*6+6]):
        for j,g in enumerate(f[:2]):
            im=Image.open(g).convert("RGB").resize((480,480)); ImageDraw.Draw(im).text((5,5),n,fill="blue")
            s.paste(im,((i%2*2+j)*490,i//2*490))
    s.save(f"views/arrows{k}.png")
