from PIL import Image
fs=["770-1180-810-1210","440-1405-480-1440","1075-1575-1115-1610","1390-785-1430-820","1205-855-1245-890"]
W=Image.new("RGB",(1230,720))
for i,f in enumerate(fs): W.paste(Image.open(f"views/map-{f}-x10.png").convert("RGB"),((i%3)*410,(i//3)*360))
W.save("scratch/tone.png")
