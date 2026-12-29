from PIL import Image
f=["scratch/v/%s.png"%c for c in "stuvwxy"]
W=Image.new("RGB",(1920,1440))
import os
for i,p in enumerate(f):
    if os.path.exists(p): W.paste(Image.open(p).convert("RGB").resize((636,476)),((i%3)*640,(i//3)*480))
W.save("scratch/m2.png")
g=["maps/3/views/sheet-map+walkable.halls+height.halls-770-1220-970-1340-x3.png","maps/5/views/sheet-map+walkable.halls+height.halls-995-740-1115-960-x3.png","maps/9/views/sheet-map+walkable.halls+height.halls-870-1030-1000-1230-x3.png","maps/8/views/sheet-map+walkable.halls+texture.halls-840-1000-1020-1240-x3.png","maps/4/views/sheet-map+texture.halls-1040-1150-1120-1210-x4.png","maps/6/views/sheet-map+texture.halls-740-1000-920-1060-x4.png","maps/6/views/sheet-map+texture.halls-930-740-1130-800-x4.png","maps/14/views/sheet-map+walkable.halls-840-980-1260-1140-x2.png"]
W=Image.new("RGB",(2800,2100))
for i,p in enumerate(g):
    im=Image.open(p).convert("RGB"); im.thumbnail((696,1040)); W.paste(im,((i%4)*700,(i//4)*1050))
W.save("scratch/m3.png")
