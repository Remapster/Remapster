from PIL import Image
I=[Image.open(f'views/{x}.png').convert('RGB') for x in('texture-overlay.L0-800-1040-960-1190-x6','floorplan-800-1040-960-1190-x6','floorplan-440-1490-560-1590-x6','floorplan-860-1300-1020-1450-x6')]
s=Image.new('RGB',(1930,1810));
for k,i in enumerate(I): s.paste(i,(970*(k%2),905*(k//2)))
s.save('scratch/four.png')
