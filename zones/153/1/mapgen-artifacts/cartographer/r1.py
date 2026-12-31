import json
p='out/drawing.svg';s=open(p,encoding='utf-8').read()
def r(a,b):
    global s
    assert s.count(a)==1,(a,s.count(a)); s=s.replace(a,b)
def add(g,x):
    global s
    i=s.index(f'<g id="{g}"'); j=s.index('</g>',i); s=s[:j]+x+'\n'+s[j:]
W='class="rm-s-wall" data-layer="walls"'
r(f'id="wall-7" {W} d="M700,497',f'id="wall-7" {W} d="M716,500 L700,497')
r('L694,526 L700,526"/>','L694,526 L700,526 L716,526"/>')
r(f'id="wall-12" {W} d="M782,588 L782,574 L787,566',f'id="wall-12" {W} data-unreached="1" d="M787,566')
r('L726,502 L700,497"/>','L726,502 L716,500"/>')
r(f'id="wall-54" {W} d="M700,526',f'id="wall-54" {W} data-unreached="1" d="M716,526')
r('L754,564 L754,585 L753,588"/>','L754,564"/>')
r(f'id="wall-55" {W} d="M753,588',f'id="wall-55" {W} d="M754,564 L754,585 L753,588')
r('L776,603 L782,591 L782,588"/>','L776,603 L782,591 L782,588 L782,574 L787,566"/>')
assert 'id="wall-56"' not in s and 'id="wall-57"' not in s and 'id="floor-9"' not in s
add('west-hall',f'<path id="wall-56" {W} d="M716,500 L714,509 L718,518 L716,526"/>')
add('middle-hall',f'<path id="wall-57" {W} d="M754,564 L765,562 L776,565 L787,566"/>')
r('L487,771 L487,774 L496,775 L500,780 L509,778 L511,779 L528,779 L531,773 L535,780 L532,782 L525,811 L526,832 L498,832 L496,813 L505,799 L505,787 L502,782 L488,776','L487,771 L488,776')
add('caves','<path id="floor-9" class="rm-f-floor_field" data-layer="floor-L0" d="M501,781 L535,780 L532,782 L525,811 L526,832 L498,832 L496,813 L505,799 L505,787 L502,782 Z"/>')
open(p,'w',encoding='utf-8').write(s)

h=json.load(open('out/handoff.json',encoding='utf-8'))
for e in h:
    if e['id']=='roots':
        e['text']="Single roots hang over or stand in tunnel mouths, such as at 1140,1518 and 1521,1131. The height map shows them as steps, but the floor is level and people walk past them, so no line is drawn. The two mouths of the chamber in F-4 are different: see chamber-bars."
h.append({"id":"chamber-bars","for":["decorator","reviewer"],"text":"Upright roots stand side by side across both mouths of the chamber in F-4, and nobody gets in. wall-56 and wall-57 are those bars, drawn as walls from side to side (E-01). The chamber behind them is a part nobody can reach (F-03): its walls wall-12 and wall-54 have data-unreached, its floor stays. The island svgq.py reach names there is meant. No arrow and no label belongs in it.","applies_to":{"box":[706,468,822,572]},"meant":True})
json.dump(h,open('out/handoff.json','w',encoding='utf-8'),indent=2,ensure_ascii=False)
