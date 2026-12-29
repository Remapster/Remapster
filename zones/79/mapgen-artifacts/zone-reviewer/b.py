from PIL import Image
off={1:(992,768),2:(1408,1088),3:(1632,1536),4:(480,1280)}
im={i:Image.open(f"maps/{i}/views/map-64-64-1984-1984-x1.png").convert("RGB") for i in off}
def pair(a,b):
  dx=off[a][0]-off[b][0]; dy=off[a][1]-off[b][1]  # px_a = px_b + d
  x0=max(64,64+dx);x1=min(1984,1984+dx);y0=max(64,64+dy);y1=min(1984,1984+dy)
  print(a,b,"in",a,x0,y0,x1,y1,"d",dx,dy)
  A=im[a].crop((x0-64,y0-64,x1-64,y1-64));B=im[b].crop((x0-dx-64,y0-dy-64,x1-dx-64,y1-dy-64))
  s=Image.new("RGB",(A.width*2+10,A.height));s.paste(A,(0,0));s.paste(B,(A.width+10,0));s.save(f"scratch/p{a}{b}.png")
  r=A.convert("L").point(lambda v:0 if v<110 else 255);g=B.convert("L").point(lambda v:0 if v<140 else 255)
  Image.merge("RGB",(r,g,g)).save(f"scratch/o{a}{b}.png")
pair(1,2);pair(2,3);pair(1,4)
