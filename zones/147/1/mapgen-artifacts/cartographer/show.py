exec(open("scratch/build.py").read())
im=Image.new("RGB",(1800,1300),"white");d=ImageDraw.Draw(im);f=lambda c:[((x-560)*1.5,(y-620)*1.5) for x,y in c]
def dr(g,c):
    for q in parts(g):
        for r in [q.exterior,*q.interiors]: d.line(f(r.coords),fill=c,width=2)
dr(G,"black")
for q in M: dr(q,"brown")
for r in rooms.values(): d.line(f(r),fill="blue",width=1)
for s in stairs: dr(s[2],"green")
im.save("scratch/show.png")
