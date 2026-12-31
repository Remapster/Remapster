L=exit.lower-delkfutts-tower
gg(){ ./mg compose 158/6 --preview --role decorator 2>&1 | tail -4; grep -o -E '<g id="agent:exit[^>]*(leader|arrow)[^>]*>.{0,330}' preview/map.svg; grep -o -E 'id="agent:exit[^"]*"' preview/map.svg; }
s(){ ./mgpy svgq.py label set $L "$@"; }
grep -rIl -i arrow . --exclude-dir=.git --exclude-dir=views | head -20
cp out/labels.json scratch/l.json
echo "--- bogus"; s leader.start=bogus leader.attach=bogus leader.end=; gg
echo "--- tail first"; cp scratch/l.json out/labels.json; s leader.end= leader.start=arrow 'anchor.map=[1316,1024]' 'label.offset=[18,-4]' 'leader.points=[[-52,0]]'; gg
echo "--- no leader"; s leader=; gg
echo "--- arrow field"; s 'arrow={"from":[1264,1024],"to":[1316,1024]}'; gg
