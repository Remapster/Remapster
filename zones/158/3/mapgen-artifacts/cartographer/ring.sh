cd .
for c in "1216 832" "1216 1216"; do for t in L0 L1; do echo "== $c $t"
awk -v c="$c" 'BEGIN{split(c,p," ");for(a=0;a<360;a+=30)for(r=16;r<=26;r++)printf "%d %d ",int(p[1]+r*cos(a*3.14159265/180)+.5),int(p[2]+r*sin(a*3.14159265/180)+.5)}' > scratch/pts.txt
./mgpy measure.py at $(cat scratch/pts.txt) --trim $t | awk '{print}' ; done; done
