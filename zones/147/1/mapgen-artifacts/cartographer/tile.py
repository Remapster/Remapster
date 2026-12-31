from PIL import Image;import glob
f=[glob.glob(f"scratch/m{k}/*map*.png")[0] for k in("J1","J2","K","E","F9")]
I=[Image.open(x).convert("RGB") for x in f];w,h=I[0].size;o=Image.new("RGB",(3*w,2*h))
for n,i in enumerate(I): o.paste(i,(n%3*w,n//3*h))
o.save("scratch/tile.png")
