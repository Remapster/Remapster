from PIL import Image
W=Image.new('RGB',(2*900,2*675))
for i,n in enumerate(('b1','b5','r15','r1')): W.paste(Image.open(f'scratch/{n}.png').convert('RGB').resize((900,675)),(i%2*900,i//2*675))
W.save('scratch/new.png')
