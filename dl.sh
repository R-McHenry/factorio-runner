# the defence loop: workshops set, robots on the short list, ROUNDS times five minutes; a save each time round
for i in $(seq $1); do NOSTOP=1 /tmp/p lib/mall.py 0 only=pipe-to-ground,pipe,flamethrower-turret,engine-unit,${ARMS:-piercing-rounds-magazine} | grep zz; /tmp/p defend.py 5 ${2:-70} | grep -v "nets left\|pierc" | cut -c1-220; /tmp/p step.py tstat >/dev/null; done
/tmp/p lib/g.py save roll$(( $(date +%s) / 60 % 3 )); /tmp/p lib/coal.py; /tmp/p step.py tstat | grep "wreck\|MANUAL"; /tmp/p lib/hot.py | head -1; /tmp/p lib/pow.py | head -1 | cut -c1-90; /tmp/p lib/ammo.py state; date
