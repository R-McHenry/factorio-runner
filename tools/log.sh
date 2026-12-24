#!/bin/sh
# log.sh NAME: when each page was laid
timeout 30 python q.py $1 "local o={} for _,l in pairs(remote.call('seed','log')) do if l.k=='deploy' and l.n>0 then o[#o+1]=string.format('p%d %.0fm x%d',l.p,l.t/3600,l.x) end end P(table.concat(o,'; '))"
