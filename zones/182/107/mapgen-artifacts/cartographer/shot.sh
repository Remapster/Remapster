./mg compose 182/107 --preview; rm -f views/map-*; ./xi crop 182 107 720,660 1470,1460 --zoom 2 --maps map >/dev/null; cp views/map-720-660-1470-1460-x2.png scratch/$1.png
