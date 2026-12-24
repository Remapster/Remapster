./mgpy scratch/labels.py
./mgpy svgq.py labels --json > scratch/l.json
./mgpy -c "import json;json.dump([l['box'] for l in json.load(open('scratch/l.json'))],open('scratch/boxes.json','w'))"
./mgpy scratch/build.py
./mgpy svgq.py labels; ./mgpy svgq.py leaders; ./mgpy svgq.py decor-check
./mg compose 104 --preview --role decorator 2>&1 | tail -5
./xi crop 104 0 300,400 2000,1760 --zoom 1 --maps map | tail -1
