#!/bin/bash
# Vulcanus, the silo's works: acid and calcite to steam, steam to water, stone to bricks, both to concrete; the silo in an assembler fed from one chest.
F=${F:-/tmp/f}; SP="$F game --file ../fk/library/spider.lua"; g() { $F game --file lua/ghost.lua "$@"; }
$SP go 112,-60 unit=spider-v | cut -c1-60; sleep 3
$F game --file lua/vdecon.lua 107.5,-53.5 105.5,-60.5 104.5,-63.5 105.5,-63.5 104.5,-62.5 105.5,-62.5 98.5,-63.5 104.5,-57.5; sleep 5
g pumpjack@104.5,-57.5/4 $(for x in 106 107 108 109 110 111 112; do echo pipe@$x.5,-56.5; done) chemical-plant@114.5,-57.5/12:acid-neutralisation pipe@116.5,-56.5 chemical-plant@118.5,-57.5/12:steam-condensation \
  $(for y in 59 58 57 56; do echo pipe@120.5,-$y.5; done) assembling-machine-2@122.5,-56.5/12:concrete assembling-machine-2@122.5,-59.5/12:concrete inserter@124.5,-56.5/4 inserter@124.5,-59.5/4 electric-furnace@126.5,-56.5 electric-furnace@126.5,-59.5 \
  inserter@128.5,-56.5/4 inserter@128.5,-59.5/4 steel-chest@129.5,-56.5 steel-chest@129.5,-59.5 medium-electric-pole@116.5,-58.5 medium-electric-pole@124.5,-57.5 medium-electric-pole@128.5,-57.5 medium-electric-pole@124.5,-62.5 medium-electric-pole@111.5,-59.5 \
  inserter@111.5,-58.5/4 storage-chest@112.5,-58.5
