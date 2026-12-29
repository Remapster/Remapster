from PIL import Image
g=["1/views/map-1210-1050-1280-1120-x6","2/views/map-1054-862-1124-932-x6","4/views/map-1021-1150-1091-1220-x6","6/views/map-861-995-931-1065-x6","8/views/map-829-994-899-1064-x6","9/views/map-860-1060-970-1170-x5","8/views/map-840-690-950-800-x5","5/views/map-990-840-1110-960-x5"]
W=Image.new("RGB",(1840,920))
for i,p in enumerate(g):
    im=Image.open("maps/"+p+".png").convert("RGB");im.thumbnail((450,450));W.paste(im,(i%4*460,i//4*460))
W.save("scratch/r1-r.png")
