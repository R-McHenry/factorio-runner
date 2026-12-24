#!/bin/bash
# chain.sh plan plan ... : each fresh, logs in /tmp/NAME.log; the save each begins from is put back from /tmp/saves first, and what it saved is kept there
S=/home/runner/factorio-toolkit/.game/main/planner/write/saves; rm -f /tmp/chain.done
for p in "$@"; do echo "== $p" >> /tmp/chain.log; F=$(sed -n 's/^from *\([a-z0-9]*\).*/\1/p' /home/runner/factorio-toolkit/challenge/$p.plan | head -1); [ "${Y---fresh}" ] && [ -n "$F" ] && [ -f /tmp/saves/$F.zip ] && ! cmp -s /tmp/saves/$F.zip $S/$F.zip && cp /tmp/saves/$F.zip /tmp/saves/$F.record.jsonl $S/
X=${Y---fresh} T=${T:-6000} /tmp/play.sh $p.plan 12 > /tmp/$p.log 2>&1
for n in $(sed -n 's/^ *save //p' /home/runner/factorio-toolkit/challenge/$p.plan); do grep -q "  save $n" /tmp/$p.log && cp $S/$n.zip $S/$n.record.jsonl /tmp/saves/; done
if ! grep -q "  save " /tmp/$p.log; then echo "$p did not save" >> /tmp/chain.log; break; fi; done; echo done > /tmp/chain.done
