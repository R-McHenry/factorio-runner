# a round when the city is under attack: the workshops on arms alone, piercing magazines, only defence is built.   fort_time.sh ROUNDS MIN
export NOSTOP=1
for i in $(seq $1); do /tmp/p lib/mall.py ${2:-3} only=gun-turret,flamethrower-turret,piercing-rounds-magazine,firearm-magazine,pipe-to-ground,pipe,medium-electric-pole,roboport,iron-gear-wheel,pipe | grep "GHOSTS" | cut -c1-600; /tmp/p lib/pierce.py 80; done
/tmp/p lib/first.py | head -2; /tmp/p step.py settle 1 .5; /tmp/p step.py tstat | grep "wrecks\|sent"; /tmp/p lib/coal.py; /tmp/p lib/pow.py | head -1 | cut -c1-120;  /tmp/p lib/ammo.py state; /tmp/p lib/hot.py | head -1; date -u
