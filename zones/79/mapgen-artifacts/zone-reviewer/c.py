from PIL import Image
off={1:(992,768),2:(1408,1088),3:(1632,1536),4:(480,1280)}
import subprocess
def strip(name,parts,z=2):
  ims=[]
  for m,k,x,y,w,h in parts:
    im=Image.open(f"maps/{m}/views/{k}-64-64-1984-1984-x1.png").convert("RGB").crop((x-64,y-64,x-64+w,y-64+h)); ims.append(im.resize((w*z,h*z),3))
  s=Image.new("RGB",(sum(i.width for i in ims)+10*len(ims),max(i.height for i in ims)),"red");x=0
  for i in ims: s.paste(i,(x,0)); x+=i.width+10
  s.save(f"scratch/{name}.png")
# mountains
strip("mt",[(1,"map",970,800,380,220),(1,"gamemap",970,800,380,220),(2,"map",860,940,420,200),(2,"gamemap",860,940,420,200)])
strip("mt2",[(2,"map",740,1240,560,160),(2,"gamemap",740,1240,560,160),(4,"map",800,1000,440,200),(4,"gamemap",800,1000,440,200)])
