#!/usr/bin/env bash
# The whole run, start to finish, hands off: play.sh FOLDER
cd "$(dirname "$0")/.."; f=$1; ./challenge/play_all.sh $f; ./challenge/play_stone.sh $f
echo "== the rest of the technologies ($(date +%H:%M))"; python challenge/drive.py $f 200 20m until=tech:planet-discovery-fulgora until=tech:explosive-rocketry until=tech:elevated-rail research=challenge/research_play.txt | tail -2; python challenge/stone.py $f
for p in gleba; do ./challenge/play_fly.sh $f $p; done
