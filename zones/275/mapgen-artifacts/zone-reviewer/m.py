import sys
from PIL import Image
import glob
f=sorted(glob.glob("scratch/v/?.png"));
for n in (0,1):
    g=f[n*9:n*9+9]; W=Image.new("RGB",(1920,1440))
    for i,p in enumerate(g): W.paste(Image.open(p).convert("RGB").resize((636,476)),((i%3)*640,(i//3)*480))
    W.save(f"scratch/m{n}.png"); print(g)
