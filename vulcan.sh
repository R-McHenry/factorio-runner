#!/bin/bash
# Vulcanus after land.sh, order by order as it worked (26h to 27h in the first play): carbide, calcite, foundry, big mining drill, tungsten plate, metallurgic packs.
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua"; g() { $F game --file lua/ghost.lua "$@"; }
c() { $F carry $1 $2 $3 $4 --name $5 on vulcanus | cut -c1-110; }        # item n in|out @x,y entity
go() { $SP go "$@" unit=spider-v | cut -c1-60; }
has() { $F game --file lua/vhas.lua item=$1 n=$2 at=$3; }                 # yes when the spider (at=spider) or the machine at X,Y holds n
till() { for k in $(seq 1 40); do [ "$(has $1 $2 $3 | head -1)" = yes ] && return; sleep 1; done; echo "never: $*"; }
g steel-chest@105.5,-63.5 inserter@105.5,-62.5/0 steel-chest@104.5,-63.5 inserter@104.5,-62.5/8
till tungsten-ore 80 spider
c lubricant-barrel 2 in @109,-61 assembling-machine-2; sleep 3
c tungsten-ore 90 in @105,-64 steel-chest; c carbon 60 in @105,-64 steel-chest
c steel-plate 50 in @109,-58 assembling-machine-2; c electronic-circuit 30 in @109,-58 assembling-machine-2; c refined-concrete 20 in @109,-58 assembling-machine-2
sleep 5
go 135,-50 166,-34; sleep 4; $SP clear radius=21 unit=spider-v; till tungsten-ore 230 spider
go 172,-5 176,30 174,58; sleep 6
g electric-mining-drill@174.5,66.5/4 $(for i in 176 177 178 179; do echo transport-belt@$i.5,66.5/4; done) medium-electric-pole@176.5,64.5 solar-panel@178.5,63.5 solar-panel@178.5,60.5 solar-panel@175.5,61.5; sleep 8
for k in 1 2 3; do $F game --file lua/pickbelts.lua surface=vulcanus x0=176 y0=66 x1=184 y1=67; sleep 3; g $(for i in 176 177 178 179 180 181 182 183; do echo transport-belt@$i.5,66.5/4; done); sleep 4; done
$F game --file lua/pickbelts.lua surface=vulcanus x0=176 y0=66 x1=184 y1=67; till calcite 60 spider
go 176,30 172,-5 135,-50 98,-57; sleep 8
c tungsten-ore 150 in @105,-64 steel-chest; c carbon 70 in @105,-64 steel-chest; till tungsten-carbide 50 104,-64
c tungsten-carbide 150 out @104,-64 steel-chest; till tungsten-carbide 50 spider
c steel-plate 50 in @109,-58 assembling-machine-2;  c electronic-circuit 30 in @109,-58 assembling-machine-2; c refined-concrete 20 in @109,-58 assembling-machine-2; c tungsten-carbide 50 in @109,-58 assembling-machine-2; till foundry 1 109,-58
c foundry 1 out @109,-58 assembling-machine-2; till foundry 1 spider
g foundry@94.5,-61.5:iron-ore-melting $(for y in 64 63 62 61 60 59 58; do echo pipe@91.5,-$y.5; done) pipe@92.5,-64.5 pipe@93.5,-64.5 pipe@92.5,-58.5 pipe@93.5,-58.5 medium-electric-pole@112.5,-51.5 solar-panel@110.5,-53.5 solar-panel@110.5,-49.5 solar-panel@113.5,-53.5 solar-panel@113.5,-49.5; sleep 6
c iron-ore 50 in @94,-61 foundry; c calcite 2 in @94,-61 foundry; sleep 8
r() { $F recipe @94,-61 foundry $1 on vulcanus | cut -c1-90; }
c tungsten-carbide 150 out @104,-64 steel-chest; till tungsten-carbide 20 spider
r big-mining-drill; c advanced-circuit 10 in @94,-61 foundry; c electric-engine-unit 10 in @94,-61 foundry; c tungsten-carbide 20 in @94,-61 foundry; c electric-mining-drill 1 in @94,-61 foundry; till big-mining-drill 1 94,-61
c big-mining-drill 1 out @94,-61 foundry; till big-mining-drill 1 spider
r tungsten-plate; c tungsten-ore 40 in @94,-61 foundry; till tungsten-plate 6 94,-61; c tungsten-plate 6 out @94,-61 foundry; till tungsten-plate 6 spider
r copper-ore-melting; c copper-ore 50 in @94,-61 foundry; c calcite 2 in @94,-61 foundry; sleep 6
r metallurgic-science-pack; c tungsten-plate 6 in @94,-61 foundry; c tungsten-carbide 9 in @94,-61 foundry; till metallurgic-science-pack 3 94,-61
$F game --file lua/camp.lua | grep "foundry@\|spider "
