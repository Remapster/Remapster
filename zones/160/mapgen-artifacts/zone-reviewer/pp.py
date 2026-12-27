import json,subprocess,sys,os,glob
from PIL import Image,ImageDraw
P=json.load(open("passages.json"))["passages"]
def crop(m,x,y,r=80,z=4,kind="map"):
    r_=subprocess.run(["./xi","crop","160",str(m),f"{x-r},{y-r}",f"{x+r},{y+r}","--zoom",str(z),"--maps",kind],capture_output=True,text=True)
    fs=[l.split(".png")[0]+".png" for l in r_.stdout.splitlines() if ".png  " in l and "sheet" not in l]
    if not fs: print(r_.stdout,r_.stderr)
    return Image.open(fs[0]).convert("RGB") if fs else Image.new("RGB",(r*2*z,)*2)
def grid(items,cols,name,r=80,z=4):
    s=r*2*z; rows=-(-len(items)//cols)
    im=Image.new("RGB",(cols*(s+6),rows*(s+26)),"white");d=ImageDraw.Draw(im)
    for i,(m,x,y,k) in enumerate(items):
        X=i%cols*(s+6);Y=i//cols*(s+26);d.text((X+4,Y+4),f"map {m} ({x},{y}) {k}",fill="black");im.paste(crop(m,x,y,r,z,k),(X,Y+22))
    im.save(name)
if __name__=="__main__":
    it=[]
    for p in P:
        if 0 in p["maps"]: continue
        for m,(x,y) in p["px"].items(): it.append((int(m),int(x),int(y),"map"))
    grid(it[:12],4,"scratch/p1.png",80,3); grid(it[12:],4,"scratch/p2.png",80,3)
    rot=[(1,579,640),(1,1216,1664),(2,1472,1602),(8,960,832),(5,1030,1024),(2,640,622),(4,832,810),(3,900,960)]
    grid([a+("map",) for a in rot]+[a+("texture",) for a in rot],4,"scratch/rot.png",80,3)
