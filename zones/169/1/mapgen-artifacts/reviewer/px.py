from PIL import Image
im=Image.open('views/map-600-560-1400-1260-x2.png').convert('RGB')
for n,x,y in [('sumpW',922,736),('bed by sumpW',930,736),('bed',960,736),('walkway',895,736),('walk ring',1000,760),('sumpS',1114,1120),('bed S',1123,1120),('bed S2',1150,1120),('bridgeN',992,800),('bed 992,790',992,790),('bed 992,807',992,807),('1120,918',1120,918),('1120,937',1120,937),('1184,1048',1184,1048),('1184,1064',1184,1064),('tunnel',1030,992),('chamber',1045,1056)]:
  print(n,(x,y),im.getpixel(((x-600)*2,(y-560)*2)))
im=Image.open('views/map-600-560-1400-1260-x2.png').convert('RGB')
for y in (630,640,648,656,664): print('y',y,[im.getpixel(((x*2)-1200,(y-560)*2)) for x in (727.5,728,728.5,732)])
