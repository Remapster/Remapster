from PIL import Image
im=Image.open('views/map-64-64-1984-1984-x1.png').convert('RGB')
for n,x,y in [('h8 -18',1010,1047),('h8 -3',983,935),('g8 0',895,1010),('attohwa 20',736,622),('chamber 0',800,900),('buburimu 20',1688,1240),('tahr 12',410,1183),('L7 -10',1500,920),('mound 4',900,870)]: print(n,[im.getpixel((x-64+d,y-64+d)) for d in (-2,0,2)])
