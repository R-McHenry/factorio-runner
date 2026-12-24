# one round: workshops MIN minutes, guards, magazines, poles, trains.   day.sh ROUNDS [MIN]
export NOSTOP=1
for i in $(seq $1); do /tmp/p lib/mall.py ${2:-8} | grep "short\|RESEARCH\|GHOSTS\|!!! S" | cut -c1-600; /tmp/p lib/post.py auto; /tmp/p lib/pierce.py 80; /tmp/p lib/ammo.py state; done
/tmp/p step.py settle 1 .5; /tmp/p step.py tstat | grep -v wait_st;  /tmp/p lib/pow.py | head -1; /tmp/p lib/hot.py | head -1; date -u
