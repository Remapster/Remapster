from PIL import Image
import json,math
m=json.load(open("heightmap.halls.json")); print(m["height"], m.get("encoding"), m.get("channels"))
im=Image.open("heightmap.halls.webp").convert("RGBA")
def h(x,y):
    r,g,b,a=im.getpixel((round(x),round(y))); return (r,g,b)
print("plat",[(x,h(x,896)) for x in range(1096,1118)])
print("spiral",[(a,h(1024-38*math.cos(math.radians(a)),1088+38*math.sin(math.radians(a)))) for a in range(-20,272,5)])
