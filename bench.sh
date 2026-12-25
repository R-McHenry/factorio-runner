#!/bin/bash
# a bench changed by hand while a play runs: bench.sh b2 roboport steel-plate=45 iron-gear-wheel=45 advanced-circuit=45 (what hop.py writes into a plan)
F=${F:-/tmp/f}; b=$1; r=$2; shift 2
case $b in b1) C=24,3 H=25,3 D=W M=27,3;; b2) C=26,8 H=26,9 D=N M=26,11;; b3) C=31,20 H=30,20 D=E M=28,20;; b4) C=24,26 H=25,26 D=W M=27,26;; esac
$F decon $H,$H; $F recipe @$M assembling-machine-1 $r; $F request @$C requester-chest "$@"; sleep ${W:-6}; $F paste inserter @$H $D ghosts
