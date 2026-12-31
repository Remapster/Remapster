import re
p='out/decor.svg'; s=open(p).read()
o=[]
def bones(i,d): o.append(f'<path id="{i}" data-layer="landmarks" class="rm-s-decoration" d="{d}"/>')
bones('bones-arena','M911 626 Q921 616 925 601 Q937 584 936 564 M925 601 Q914 596 905 600 M921 611 Q910 605 901 609 M926 600 Q934 602 938 609 M923 608 Q931 611 935 619 M917 619 Q926 621 930 629')
bones('bones-west','M782 1155 Q795 1146 811 1154 Q830 1167 852 1167 M823 1161 Q828 1157 827 1151 M832 1165 Q838 1160 837 1153 M841 1167 Q845 1161 843 1155 M849 1167 Q852 1161 849 1155 M818 1158 Q816 1168 809 1174 M829 1164 Q831 1170 827 1176')
bones('bones-south','M860 1258 Q866 1270 878 1281 M862 1262 Q871 1259 874 1250 M866 1268 Q878 1265 882 1255 M871 1274 Q883 1272 888 1262 M876 1279 Q887 1279 892 1271')
def st(i,n,x,y,k,w,h,ax,ay,layer='landmarks'):
    r=lambda v:round(v,1)
    o.append(f'<use id="{i}" data-layer="{layer}" href="#rm-{n}" x="{r(x-ax*k)}" y="{r(y-ay*k)}" width="{r(w*k)}" height="{r(h*k)}"/>')
c=(60,56,30,54)
for i,x,y,k in [('plant-1',790,1136,.95),('plant-2',830,1226,.92),('plant-3',878,1184,.9),('plant-4',1261,1053,.92),('plant-5',1258,1138,.9)]: st(i,'canopy',x,y,k,*c)
st('tree-hillock','tree',926,750,.95,44,52,22,50,'decorations')
s=re.sub(r'(<g id="gully"[^>]*>\n).*?(</g>)',lambda m:m[1]+'\n'.join(o)+'\n'+m[2],s,count=1,flags=re.S)
open(p,'w').write(s)
