#!/bin/bash
# chain.sh plan plan ... : each fresh, logs in /tmp/NAME.log
for p in "$@"; do X=--fresh T=580 /tmp/play.sh $p.plan 12 > /tmp/$p.log 2>&1; done; echo done > /tmp/chain.done
