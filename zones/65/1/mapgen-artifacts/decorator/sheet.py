from PIL import Image
f=['350-510-420-580','540-1152-610-1222','1113-1211-1183-1281','1376-1339-1446-1409']
im=Image.new('RGB',(1290,1320),'white')
for i,n in enumerate(f): im.paste(Image.open(f'views/map-{n}-x8-ruler.png').convert('RGB'),((i%2)*645,(i//2)*660))
im.save('scratch/four.png')
