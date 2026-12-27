from PIL import Image
f=[Image.open('views/r%d.png'%i).convert('RGB').resize((900,675)) for i in (1,2,3)]
W=Image.new('RGB',(1808,1360));[W.paste(i,((k%2)*908,(k//2)*683)) for k,i in enumerate(f)];W.save('scratch/m2.png')
