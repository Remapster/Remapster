from PIL import Image
im=Image.open('views/map-960-1088-1216-1344-x5.png').convert('RGB')
for n,(x,y) in dict(paper=(1150,1200),hall=(1025,1160),hall2=(1025,1215),shelfW=(1008,1185),shelfW2=(1010,1179),shelfE=(1039,1182),shelfE2=(1040,1174),shelfS=(1050,1230),shelfS2=(1069,1236),nearW=(1018,1186),pit=(1052,1180)).items():
    print(n,im.getpixel((int((x-960)*5),int((y-1088)*5))))
