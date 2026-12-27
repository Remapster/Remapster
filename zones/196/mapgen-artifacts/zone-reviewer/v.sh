./mg view 196 1 --at 992,900 --yaw 0 --pitch -10 --height 56 --out views/a.png
./mg view 196 1 --at 992,835 --yaw 180 --pitch -5 --height 52 --out views/b.png
./mg view 196 15 --at 992,900 --yaw 0 --pitch -10 --height 36 --out views/c.png
./mg view 196 15 --at 1184,775 --yaw 0 --pitch -5 --height 43 --out views/d.png
./mg view 196 17 --at 976,890 --yaw 20 --pitch -5 --height 5 --out views/e.png
./xi crop 196 1 900,750 1090,960 --zoom 5 --maps texture,height --trim cavern-upper 2>&1 | tail -3
./xi crop 196 15 1160,1090 1290,1150 --zoom 6 --maps map,texture,height | grep '  sheet$'
