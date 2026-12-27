from PIL import Image
b='maps/'
def g(f,cols,w,h,out):
  o=Image.new('RGB',(cols*w,-(-len(f)//cols)*h))
  for i,n in enumerate(f):
    im=Image.open(b+n).convert('RGB');im.thumbnail((w-6,h-6));o.paste(im,((i%cols)*w,(i//cols)*h))
  o.save('scratch/'+out)
s='16/views/sheet-map+texture.palace-%s-x8.png';r='15/views/sheet-map+texture.palace-%s-x6.png'
g([s%x for x in('480-928-544-992','1504-928-1568-992','736-1504-800-1568','1248-1504-1312-1568')],2,1000,570,'p.png')
g([r%x for x in('864-544-928-608','480-1062-544-1126','1504-794-1568-858','870-1504-934-1568','1382-1504-1446-1568')],2,926,536,'q.png')
