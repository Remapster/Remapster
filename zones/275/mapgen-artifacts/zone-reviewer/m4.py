from PIL import Image
import glob,os
W=Image.new("RGB",(1920,1920))
for i,p in enumerate(["scratch/v/%s.png"%c for c in "ABCDEF"]):
    if os.path.exists(p): W.paste(Image.open(p).convert("RGB").resize((636,476)),((i%3)*640,(i//3)*480))
k=0
for m in (1,3,6,7):
    for p in glob.glob(f"maps/{m}/views/sheet-map+texture.halls+height*x4.png"):
        im=Image.open(p).convert("RGB"); im.thumbnail((476,900)); W.paste(im,(k*480,970)); k+=1
W.save("scratch/m4.png")
