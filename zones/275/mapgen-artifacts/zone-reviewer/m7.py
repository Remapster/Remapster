from PIL import Image
W=Image.new("RGB",(1840,1860)); W.paste(Image.open("scratch/r1-r.png"),(0,0))
for i,n in enumerate(("s9","s5","s8","s3")):
    W.paste(Image.open(f"scratch/v/{n}.png").convert("RGB").resize((612,460)),(i%3*614,930+i//3*462))
W.save("scratch/r1-s.png")
