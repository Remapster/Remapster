from PIL import Image
im=Image.open('maps/16/views/texture.oubliette-448-704-1600-1472-x2.png').convert('L')
V=[(1120,840),(1120,888),(800,1032),(800,1080),(928,1160),(928,1208),(1312,1032),(1312,1080),(1120,1224),(1120,1272)]
H=[(648,1120),(696,1120),(968,928),(1000,928),(1032,928),(1080,928),(840,992),(888,992),(1032,992),(1080,992),(968,1120),(1016,1120),(840,1248),(888,1248),(1160,1184),(1208,1184)]
def g(x,y): return im.getpixel((int((x-448)*2),int((y-704)*2)))
def row(f):
  return ''.join('#' if v>235 else ('+' if v>60 else '.') for v in f)
for x,y in V: print('V',x,y,[row(g(x+d/2,y+o) for d in range(-16,17)) for o in(-.5,0)])
for x,y in H: print('H',x,y,[row(g(x+o,y+d/2) for d in range(-24,25)) for o in(-.5,0)])
