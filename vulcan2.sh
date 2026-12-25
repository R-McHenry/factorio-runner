#!/bin/bash
# Vulcanus after land.sh, order by order as it worked (26h to 27h in the first play): carbide, calcite, foundry, big mining drill, tungsten plate, metallurgic packs.
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua"; g() { $F game --file lua/ghost.lua "$@"; }
c() { $F carry $1 $2 $3 $4 --name $5 on vulcanus | cut -c1-110; }        # item n in|out @x,y entity
go() { $SP go "$@" unit=spider-v | cut -c1-60; }
has() { $F game --file lua/vhas.lua item=$1 n=$2 at=$3; }                 # yes when the spider (at=spider) or the machine at X,Y holds n
till() { for k in $(seq 1 40); do [ "$(has $1 $2 $3 | head -1)" = yes ] && return; sleep 1; done; echo "never: $*"; }
g steel-chest@105.5,-63.5 inserter@105.5,-62.5/0 steel-chest@104.5,-63.5 inserter@104.5,-62.5/8
till tungsten-ore 80 spider
r() { $F recipe @94,-61 foundry $1 on vulcanus | cut -c1-90; }
c big-mining-drill 1 out @94,-61 foundry; till big-mining-drill 1 spider
r tungsten-plate; c tungsten-ore 40 in @94,-61 foundry; till tungsten-plate 6 94,-61; c tungsten-plate 6 out @94,-61 foundry; till tungsten-plate 6 spider
r copper-ore-melting; c copper-ore 50 in @94,-61 foundry; c calcite 2 in @94,-61 foundry; sleep 6
r metallurgic-science-pack; c tungsten-plate 6 in @94,-61 foundry; c tungsten-carbide 9 in @94,-61 foundry; till metallurgic-science-pack 3 94,-61
$F game --file lua/camp.lua | grep "foundry@\|spider "
