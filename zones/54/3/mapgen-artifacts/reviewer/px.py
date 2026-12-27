from PIL import Image
a=Image.open('scratch/map-850-840-940-930-x10.png').convert('RGB')
for y in (842,850,858,862):
  print(y,[a.getpixel((int((x-850)*10),(y-840)*10)) for x in (870,878,884,885.5,886.5,888,900)])
b=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for y in (740,760,780,800,820,840,855):
  print(y,[b.getpixel((x-64,y-64)) for x in (840,860,876,882,885,887,890,900)])
for y in (1180,1200,1230,1260,1300):
  print(y,[b.getpixel((x-64,y-64)) for x in (920,940,960,975,985,990,993,1000)])
