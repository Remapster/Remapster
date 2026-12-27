from PIL import Image
import sys
v="views/view_"
import glob
fs=[f for f in sorted(glob.glob("views/view_*.png")) if "1024_800" not in f]
print(fs)
W=Image.new("RGB",(1540,390*((len(fs)+1)//2)))
for i,f in enumerate(fs):
    W.paste(Image.open(f).convert("RGB").resize((768,384)),(770*(i%2),390*(i//2)))
W.save("scratch/m.png")
