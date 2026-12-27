from PIL import Image
o=Image.new("RGB",(1700,1500))
for i,h in enumerate(["146.4","146.5","147","148"]):
    im=Image.open(f"scratch/h{h}.png").convert("RGB").crop((440,460,830,800)).resize((845,737))
    o.paste(im,((i%2)*850,(i//2)*745))
o.save("scratch/crops.png")
