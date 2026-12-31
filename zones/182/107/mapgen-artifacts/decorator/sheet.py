from PIL import Image
def sheet(names,out,cols,w,h):
    s=Image.new('RGB',(cols*w,-(-len(names)//cols)*h),'white')
    for i,n in enumerate(names):
        m=Image.open('views/'+n).convert('RGB'); m.thumbnail((w,h)); s.paste(m,(i%cols*w,i//cols*h))
    s.save('views/'+out)
sheet([f'td_{k}.png' for k in 'nw se s w c ss'.split()],'sheet1.png',3,680,510)
sheet(['w1.png','c1.png','ss1.png','e1.png'],'sheet2.png',2,900,675)
