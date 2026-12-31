import re
p='out/drawing.svg'; s=open(p).read()
s,n=re.subn(r'<path id="wall-10".*?/>\n<path id="ledge-11".*?/>','<path id="wall-10" class="rm-s-wall" data-layer="walls" data-pit="1" d="M494,1132 L506,1131 L511,1139 L513,1153 L520,1162 L530,1168 L536,1179 L534,1191 L524,1195 L513,1193 L506,1182 L501,1170 L489,1166 L465,1162 L457,1154 L460,1138 Z"/>',s); assert n==1
s,n=re.subn(r'<path id="ledge-1[67]".*?/>\n','',s); assert n==2
open(p,'w').write(s)
