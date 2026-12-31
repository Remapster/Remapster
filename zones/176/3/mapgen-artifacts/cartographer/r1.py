import json,re
p='out/drawing.svg'; s=open(p).read()
shore="L511,1139 L516,1146 L525,1149 L535,1147 L553,1147 L557,1158 L549,1177 L556,1190 L567,1195 L571,1206 L571,1210"
w10="L513,1153 L520,1162 L530,1168 L536,1179 L534,1191 L524,1195 L513,1193 L506,1182 L501,1170 L489,1166"
old="L511,1139 "+w10+" L501,1192 L517,1203 L564,1214 L586,1201"
def sub(m):
  assert m.group(0).count(old)==1
  return m.group(0).replace(old,shore+" L586,1201")
s=re.sub(r'<path id="floor-1"[^>]*>',sub,s)
s,n=re.subn(r'(<path id="wall-2"[^>]*?L564,1214) (L586,1201)',r'\1 L571,1210 \2',s); assert n==1
d="M"+shore[1:]+" L564,1214 L517,1203 L501,1192 L489,1166 "+" ".join(reversed(w10.split()[:-1]))+" Z"
line=f'<path id="wall-26" class="rm-s-water_edge" data-layer="walls" data-landing="1" d="{d}"/>\n'
a='</g>\n<g id="deck-chamber"'; assert s.count(a)==1
open(p,'w').write(s.replace(a,line+a))
