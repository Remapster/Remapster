from PIL import Image
def sheet(out,W,H,items):
    S=Image.new('RGB',(W,H))
    for g,x,y in items: S.paste(Image.open('maps/'+g).convert('RGB'),(x,y))
    S.save(out)
sheet('scratch/s_a.png',2040,1320,[('1/views/map-480-540-1568-1520-x1.png',0,0),('1/views/map-780-1345-830-1395-x8.png',1090,0),('1/views/map-575-600-705-740-x4.png',1500,0),('1/views/map-960-1090-1090-1200-x4.png',1090,570)])
sheet('scratch/s_b.png',2030,1330,[('2/views/map-280-400-600-840-x3.png',0,0),('2/views/map-1440-400-1768-840-x2.png',965,0),('2/views/map-560-1280-760-1560-x2.png',1625,0),('15/views/map-890-1220-1040-1340-x3.png',965,890)])
sheet('scratch/s_c.png',1870,1590,[('4/views/map-760-690-1290-1090-x2.png',0,0),('4/views/map-760-1090-1290-1480-x2.png',0,805),('15/views/map-930-840-1130-1160-x4.png',1065,0)])
sheet('scratch/s_d.png',1540,725,[('2/views/map-680-600-1370-1320-x1.png',0,0),('5/views/map-820-760-1240-960-x2.png',695,0)])
