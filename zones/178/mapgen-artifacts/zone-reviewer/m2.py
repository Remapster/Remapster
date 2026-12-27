from PIL import Image
f=['maps/2/views/map-448-576-704-832-x2.png','maps/3/views/map-704-576-960-960-x2.png','maps/5/views/map-832-704-1088-1088-x2.png','maps/15/views/map-960-832-1344-1088-x2.png']
W=Image.new('RGB',(512*3+768,768)); x=0
for g in f:
    i=Image.open(g).convert('RGB'); W.paste(i,(x,0)); x+=i.width
W.save('scratch/crops.png')
f=[f'maps/{m}/views/map-64-64-1984-1984-x1.png' for m in (2,3,4,5,15)]
W=Image.new('RGB',(3*900,2*900))
for i,g in enumerate(f): W.paste(Image.open(g).convert('RGB').crop((200,250,1700,1750)).resize((900,900)),(i%3*900,i//3*900))
W.save('scratch/all.png')
