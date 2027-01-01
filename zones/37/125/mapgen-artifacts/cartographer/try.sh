cd .
./mg tone 37/125 --lowest=$1 --main=$2 --highest=$3 | sed -n 3,4p
./mg compose 37/125 --preview | tail -n +2
./mgpy scratch/px.py preview/map.png | tr '\n' ';'; echo
./mgpy -c "
import re
s=open('preview/map.svg').read(); i=s.index('shading.gen.tone'); 
for m in re.finditer(r'<path id=\"(tone[^\"]*)\" fill=\"([^\"]*)\"[^>]*? d=\"([^\"]*)\"',s):
  n=[float(v) for v in re.findall(r'-?\d+\.?\d*',m[3])]; print(m[1],m[2],'bbox px',4*min(n[::2]),4*min(n[1::2]),4*max(n[::2]),4*max(n[1::2]),m[3].count('M'))"
