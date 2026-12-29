i=0
for t in reach_yalm=4 reach_yalm=6 waist_yalm=0.5 cliff_drop_yalm=0.6 tracers=city-wall-tracer; do
 i=$((i+1)); echo "== $t"; ./mg extract walls 86/10 --preview --trim hollow --try $t; ls -t views/*.png|head -1
 cp "$(ls -t views/walls*.png|head -1)" scratch/t$i.png
done
./mgpy -c "
from PIL import Image
W=Image.new('RGB',(2100,1160))
for i in range(5):
  im=Image.open(f'scratch/t{i+1}.png').convert('RGB');s=im.size[0]/512
  W.paste(im.crop([int(s*a) for a in (220,226,316,304)]).resize((700,568)),(i%3*700,i//3*580))
W.save('scratch/tries.png')"
