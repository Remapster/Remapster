from PIL import Image
im=Image.open('scratch/map-820-750-1230-1295-x2.png').convert('RGB')
for n,x,y in [('north hall',1000,800),('N corr',1016,850),('N stair top',1016,915),('north ch',1005,940),('NE ch',1070,880),('NE corr',1070,965),('NW corr',970,955),('west ch',940,1010),('west neck',910,1030),('west hall',860,1000),('west hall edge',890,970),('east ch',1070,1005),('east neck',1140,1030),('east hall',1190,1000),('south ch',1005,1070),('SW ch',940,1135),('S corr low',1016,1130),('S corr high',1016,1175),('south hall',1000,1250)]:
    print(n,(x,y),im.getpixel(((x-820)*2,(y-750)*2)))
