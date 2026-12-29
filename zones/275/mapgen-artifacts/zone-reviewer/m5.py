from PIL import Image,ImageDraw
for k in range(4):
    W=Image.new("RGB",(1900,1700))
    for j in range(4):
        i=k*4+j+1; im=Image.open(f"maps/{i}/views/map-560-560-1500-1400-x1.png").convert("RGB")
        ImageDraw.Draw(im).text((8,8),f"map {i}",fill="black"); W.paste(im,((j%2)*950,(j//2)*850))
    W.save(f"scratch/r1-{k}.png")
