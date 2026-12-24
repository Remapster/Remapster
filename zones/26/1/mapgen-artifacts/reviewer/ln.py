from PIL import Image
im=Image.open('views/map-704-576-1600-1600-x1.png').convert('RGB')
def r(n,f,rng): print(n,[ (t,im.getpixel((f(t)[0]-704,f(t)[1]-576))) for t in rng])
r('0q8',lambda t:(t,819),range(1258,1216,-3))
r('0qf',lambda t:(t,1229),range(1258,1216,-3))
r('0q9',lambda t:(1350,t),range(838,796,-3))
r('0qd',lambda t:(t,1159),range(1392,1434,3))
r('0qc shop',lambda t:(t,877),range(1495,1537,3))
r('0qg shop',lambda t:(1363,t),range(1314,1356,3))
