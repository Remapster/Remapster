from PIL import Image
im=Image.open('views/map-760-824-1290-1096-x3.png').convert('L')
g=lambda x,y: im.getpixel((int((x-760)*3+1),int((y-824)*3+1)))
def run(f,c):
    n=0
    for s in(1,-1):
        k=0
        while k<60 and f(c+s*k/3)>110:k+=1
        n+=k
    return (n-1)/3
for x,y in((838,864),(890,928),(1158,928),(1210,928)): print('v',x,y,run(lambda t:g(x,t),y))
for x,y in((864,890),(1184,902),(928,1030),(1120,1030)): print('h',x,y,run(lambda t:g(t,y),x))
