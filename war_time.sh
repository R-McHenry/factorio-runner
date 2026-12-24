# minutes of the workshops on arms alone, posts set out, magazines topped up:  war_time.sh ROUNDS
export NOSTOP=1
for i in $(seq $1); do /tmp/p lib/mall.py 5 only=gun-turret,piercing-rounds-magazine,firearm-magazine,military-science-pack,grenade,stone-wall | grep "short\|RESEARCH" | cut -c1-300; /tmp/p lib/post.py auto; /tmp/p lib/ammo.py top; done; /tmp/p step.py settle 1 .5; /tmp/p lib/hot.py | cut -c1-300; /tmp/p lib/pow.py | head -1
