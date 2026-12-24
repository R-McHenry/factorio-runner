#!/bin/bash
# chain.sh plan plan ... : each fresh, logs in /tmp/NAME.log
for p in "$@"; do echo "== $p" >> /tmp/chain.log; X=--fresh T=${T:-580} /tmp/play.sh $p.plan 12 > /tmp/$p.log 2>&1; if ! grep -q "  save " /tmp/$p.log; then echo "$p did not save" >> /tmp/chain.log; break; fi; done; echo done > /tmp/chain.done
