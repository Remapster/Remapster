from PIL import Image
def sh(s,o,n):
  W=Image.new('RGB',(n*800,-(-len(s)//n)*600))
  for i,c in enumerate(s): W.paste(Image.open(f'views/{c}.png').convert('RGB').resize((800,600)),((i%n)*800,(i//n)*600))
  W.save(o)
sh('abcdef','views/six.png',2)
