p='out/decor.svg'; s=open(p).read()
V=lambda xs,a,b:' '.join(f'M{x},{a} L{x},{b}' for x in xs)
H=lambda ys,a,b:' '.join(f'M{a},{y} L{b},{y}' for y in ys)
F=[('stairs-west-1',V(range(769,795,5),1050,1062)),
('stairs-west-2',H(range(999,1050,5),794,806)),
('stairs-west-3',V(range(807,858,5),986,998)),
('stairs-west-4',H(range(999,1050,5),858,870)),
('stairs-west-5',V(range(870,896,5),1050,1062))]
b=''.join(f'<path id="{i}" class="rm-s-stair" data-layer="stairs" d="{d}"/>\n' for i,d in F)
t='<g id="west-way" data-name="West way">\n'
assert t in s and 'stairs-west-1' not in s
open(p,'w').write(s.replace(t,t+b))
