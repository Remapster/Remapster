from PIL import Image
n=["740-715-800-775","1180-930-1260-1000","1180-1080-1260-1135","470-1360-550-1415","1520-1060-1580-1180","1370-1095-1420-1145"]
W=Image.new('RGB',(1520,1180));x=y=0;h=0
for k in n:
  i=Image.open(f'views/map-{k}-x6.png').convert('RGB')
  if x+i.width>1520:x=0;y+=h+10;h=0
  W.paste(i,(x,y));x+=i.width+10;h=max(h,i.height)
W.save('scratch/m.png')
