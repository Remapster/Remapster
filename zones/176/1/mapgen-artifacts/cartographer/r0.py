P='out/drawing.svg'; s=open(P,encoding='utf8').read()
def sub(a,b):
    global s
    assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# F012
sub('L1043,959 L1036,947 L1036,945 L1032,938','L1043,959 L1038,947 L1032,938')
# ticket: floor of the low rock without the pool
sub('L391,770 L396,780 L397,780 L397,779 L410,774 L427,762','L391,770 L396,767 L404,766 L412,767 L417,769 L427,762')
sub('M397,780 L396,780 L391,770','M397,779 L391,770')
sub('<path id="ledge-43" class="rm-s-wall_built" data-layer="walls" d="M433,691 L409,691 L409,750 L391,750 L391,770 L397,779"/>',
 '<path id="wall-48" class="rm-s-wall" data-layer="walls" d="M397,779 L391,770 L396,767 L404,766 L412,767 L417,769"/>')
open(P,'w',encoding='utf8').write(s)
