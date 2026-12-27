from PIL import Image
o=Image.new("RGB",(1610,1610))
for i,x in enumerate(open("scratch/l").read().split()[::-1]): o.paste(Image.open(x).convert("RGB"),(i%2*810,i//2*810))
o.save("scratch/m3.png")
