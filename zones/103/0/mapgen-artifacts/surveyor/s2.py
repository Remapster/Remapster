from PIL import Image
import glob
f=sorted(glob.glob("views/dunes-tex-27*.png")+glob.glob("views/dunes-tex-132-170*.png")+glob.glob("views/dunes-tex-300*.png"))
print(f)
s=Image.new("RGB",(2100,700))
for i,p in enumerate(f[:3]): s.paste(Image.open(p).convert("RGB").resize((700,700)),(i*700,0))
s.save("scratch/s2.png")
