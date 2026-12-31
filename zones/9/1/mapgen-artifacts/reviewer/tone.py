from PIL import Image
im=Image.open('views/map-960-832-1088-960-x8.png').convert('RGB')
for x,y in [(975,945),(972,948),(992,925),(1010,945),(1072,945),(1076,948),(1056,930),(1036,945),(992,860)]:
  print(x,y,im.getpixel(((x-960)*8,(y-832)*8)))
