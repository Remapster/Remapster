from PIL import Image, ImageChops
a,b=[Image.open(x).convert('RGB') for x in('scratch/before.png','preview/map.png')]
print(a.size,b.size,ImageChops.difference(a,b).getbbox())
