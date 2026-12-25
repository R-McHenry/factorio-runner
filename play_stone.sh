#!/usr/bin/env bash
# The second half, after play_all.sh: the stone is spent and the ship gets its engines.  play_stone.sh FOLDER
# Order matters: better modules stand in labs, packs and furnaces BEFORE a stone is touched. 775 stone stays for 1,410 rails; the rest becomes bricks.
cd "$(dirname "$0")/.."; f=$1; g() { python -m fk game --sim --folder .game/$f --file challenge/lua/"$@"; }
d() { python challenge/drive.py $f "$@" research=challenge/research_play.txt | tail -2; }; run() { python -m fk sim run $1 --folder .game/$f >/dev/null; }; say() { echo "== $* ($(date +%H:%M))"; }
B="pipe=60"; have() { python -m fk game --sim --folder .game/$f --file challenge/lua/have.lua go $1; }
if [ "$2" != packs ]; then
say bricks; python -m fk sim save oil --folder .game/$f; g bill.lua u=1 $B productivity-module=8 productivity-module-2=6; d 30 20m until=productivity-module-2:4
g smelt.lua go n=2 bricks=9999 modules=productivity-module-2; g bill.lua ring=S stone=30; g bill.lua u=1 $B
# read it every game minute: two furnaces eat 75 stone a minute (at ten-minute steps the replay smelted 400 too many)
for k in $(seq 200); do run 1m; [ "$(have stone)" -le 790 ] && break; done; g bill.lua ring=S stone=0; g smelt.lua go steel=1 n=2; g pick.lua go item=stone; run 1m; g unjam.lua go; run 1m; (cd challenge; python make_ship.py s12 | head -1); challenge/build.sh $f s12 1m | grep paste; have stone; have stone-brick
fi      # play_stone.sh FOLDER packs: goes on from the save `bricks`. Of the furnaces taken down below none may be the last one for steel (4 22)
say "packs of stone"; python -m fk sim save bricks --folder .game/$f; g bill.lua u=1 $B stone-wall=20 grenade=10 piercing-rounds-magazine=10 iron-stick=60; g bill.lua u=2 rail=20 electric-furnace=1 productivity-module=4 transport-belt=30 inserter=20 firearm-magazine=20
g bill.lua ring=N stone=24 iron-stick=24 rail=30 stone-brick=18 stone-wall=8 grenade=8 >/dev/null; g unjam.lua go; g limit.lua go military-science-pack=1000 production-science-pack=1000 >/dev/null
# with five furnaces gone the ore comes faster than it is smelted or thrown away and fills the hold: hence the high limit for plates, and rounds, which the flight wants and the packs need
# walls stop when the bricks left are what the purple packs' furnaces want
for k in $(seq 900); do d 0.17 10m >/dev/null; b=$(have stone-brick); p=$(have made:production-science-pack); [ $((k % 30)) = 0 ] && echo "bricks $b purple $p military $(have made:military-science-pack)"
 m=$(have made:military-science-pack); [ "$p" -ge 100 ] && [ -z "$u" ] && { u=1; say "five furnaces go into the packs too"; g limit.lua go iron-plate=3000 >/dev/null; for y in "-3 34" "4 34" "-3 22" "-3 28" "4 28"; do set -- $y; g take.lua go name=electric-furnace x0=$(($1-1)) x1=$(($1+1)) y0=$(($2-1)) y1=$(($2+1)); done; }
 { [ "$m" -ge 915 ] || [ "$b" -lt 10 ] || [ "$b" -le $(( (158 - p) * 10 / 3 - (u ? 50 : 0) + 10 )) ]; } && [ -z "$w" ] && { w=1; say "walls end"; g bill.lua u=1 $B iron-stick=60; }
 [ "$p" -ge 157 ] && [ -z "$r" ] && { r=1; say "rails end"; g bill.lua u=2 firearm-magazine=1500 transport-belt=30 inserter=20; }
 [ -n "$w" ] && [ -n "$r" ] && break; done
python challenge/stone.py $f; python -m fk sim save stone --folder .game/$f
