#!/bin/bash
# station2.sh FOLDER NAME: after station.sh, once the guns are loaded: the rest of the station by mixed rockets, then the silo flies what it eats by itself
F=$1; P=$2; cd "$(dirname $0)/.."
s() { challenge/ship.sh $F $P "$@" | tail -2; }
s space-platform-foundation=50
s asteroid-collector=3 crusher=2 electric-furnace=1 assembling-machine-2=1 inserter=12 medium-electric-pole=2
s iron-plate=700 carbon=100 repair-pack=20
s space-platform-foundation=50
s solar-panel=6 gun-turret=2 inserter=5 space-platform-foundation=20 carbon=300
