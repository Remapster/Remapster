from PIL import Image, ImageDraw
P=["704_704","1024_704","1024_864","1344_1024","1024_1184","704_1344","1024_1344"]
import glob
im=Image.new("RGB",(2000,1000)); d=ImageDraw.Draw(im)
for i,p in enumerate(P):
    f=[x for x in glob.glob(f"views/view_{p}_yaw0_pitch-90*.png") if "h3.4" not in x][0]
    im.paste(Image.open(f).convert("RGB").resize((495,495)),((i%4)*500,(i//4)*500)); d.text(((i%4)*500+5,(i//4)*500+5),p,fill="red")
im.save("scratch/partitions.png")
