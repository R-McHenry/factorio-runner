# load 7: the same save, guns first.
/tmp/p lib/g.py load keep20 | tail -1 | cut -c1-900
/tmp/p /tmp/rq.py
/tmp/p seed/s42.py go; /tmp/p seed/s43.py go; /tmp/p seed/s44.py go 507,404,S 615,404,S 118,404,S 626,381,E 626,261,E 350,404,S 395,404,S 230,404,S; /tmp/p lib/portat.py 126,394 500,393 612,393 621,372 621,255
/tmp/p lib/post.py 507,417,14 615,417,14 640,381,14 640,261,12 118,418,6
/tmp/p defend.py take
NOSTOP=1 /tmp/p lib/mall.py 0 only=pipe-to-ground,pipe,flamethrower-turret,gun-turret,piercing-rounds-magazine | grep zz
/tmp/p defend.py 4 60
/tmp/p lib/hot.py | head -1
