#!/usr/bin/env bash
# The whole run, start to finish, hands off: play.sh FOLDER   (play.sh FOLDER packs: from the save `bricks` on; fly, rest: only what comes after)
cd "$(dirname "$0")/.."; f=$1; [ -n "$2" ] || ./challenge/play_all.sh $f; [ "$2" = fly ] || [ "$2" = rest ] || ./challenge/play_stone.sh $f $2
[ "$2" = rest ] || ./challenge/play_fly.sh $f gleba
echo "== the rest of the technologies ($(date +%H:%M))"; python challenge/drive.py $f 200 20m until=tech:planet-discovery-fulgora until=tech:explosive-rocketry until=tech:elevated-rail research=challenge/research_play.txt | tail -2; python challenge/stone.py $f
