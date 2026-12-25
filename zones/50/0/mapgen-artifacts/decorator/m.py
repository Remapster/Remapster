from PIL import Image
o=Image.new('RGB',(1840,570));x=0
for b in("1300-960-1376-1030","1410-960-1486-1030","1410-1145-1486-1215"):
    o.paste(Image.open(f'views/gamemap-{b}-x8.png').convert('RGB'),(x,0));x+=612
o.save('scratch/v.png')
