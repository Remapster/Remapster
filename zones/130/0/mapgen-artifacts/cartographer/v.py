from PIL import Image
a=Image.open('scratch/before.png').convert('RGB');b=Image.open('preview/map.png').convert('RGB')
k=b.width/2048
print(b.size)
bx=[(1230,740,1430,1060),(620,740,830,1060),(860,600,1190,740),(720,1110,1320,1250),(870,1090,1180,1370)]
for n,q in enumerate(bx):
    q=tuple(int(v*k) for v in q); z=2 if n==3 else 3
    ims=[i.crop(q) for i in(a,b)]; w,h=ims[0].size
    v=n in(2,3)
    o=Image.new('RGB',(w,2*h+6) if v else (2*w+6,h)); o.paste(ims[0],(0,0)); o.paste(ims[1],(0,h+6) if v else (w+6,0))
    f=min(z,1600/o.width); o.resize((int(o.width*f),int(o.height*f)),3).save(f'views/p{n}.png')
