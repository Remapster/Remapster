t(){ sed -i "s#^ctx=.*#ctx=[('north-west-tunnels','$1'),('north-west-tunnels','$2'),#" scratch/build.py; ./mgpy scratch/build.py; ./mg compose 65/3 --preview >/dev/null; ./xi crop 65 3 670,770 790,870 --zoom 4 --maps map --out views/$3 >/dev/null; }
t '699,832 709,832 703,803 693,803' '736,795 736,805 704,790 704,780' A
t '699,832 709,832 704,802 694,802' '736,795 736,805 705,788 705,778' B
