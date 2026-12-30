from PIL import Image,ImageChops
a=Image.open('scratch/before/map-720-840-1250-1250-x3.png').convert('RGB');b=Image.open('views/map-720-840-1250-1250-x3.png').convert('RGB')
bb=ImageChops.difference(a,b).point(lambda v:255 if v>2 else 0).getbbox()
print(bb, bb and (720+bb[0]/3,840+bb[1]/3,720+bb[2]/3,840+bb[3]/3))
