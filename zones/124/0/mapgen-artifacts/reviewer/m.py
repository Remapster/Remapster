from PIL import Image;import glob
W=Image.new('RGB',(1340,780))
for i in range(6):
  W.paste(Image.open(glob.glob(f'scratch/pit{i+1}/map*.png')[0]).convert('RGB'),((i%3)*446,(i//3)*386))
W.save('scratch/pits.png')
