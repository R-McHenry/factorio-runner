"""bench: after s2, the platform's drawing as ghosts; rockets bring floor and machines; packs come down to the pad"""
import sys, importlib; sys.path.insert(0,'challenge/lib'); sys.path.insert(0,'challenge/bench'); sys.path.insert(0,'challenge')
from space import *
import re; src=open('challenge/bench/s2.py').read(); exec(src[src.index('def orbit'):src.index('import time')])
g=Game(sys.argv[1]); g.studies=False; sf='platform-1'; b=science()
g.lua("local n=0 for _,s in pairs(S.find_entities_filtered{name='storage-chest'}) do s.insert{name='processing-unit',count=200} s.insert{name='low-density-structure',count=200} s.insert{name='rocket-fuel',count=200} end S.find_entities_filtered{name='storage-chest'}[2].insert{name='medium-electric-pole',count=20} S.find_entities_filtered{name='storage-chest'}[2].insert{name='solar-panel',count=4} S.find_entities_filtered{name='storage-chest'}[2].insert{name='decider-combinator',count=10}")
print(paste_on(g,sf,b)); join(g,sf)
packs_down(g)
for i in range(16):
    g.run(300); print(g.clock(), orbit(), 'pad', g.lua("rcon.print(S.find_logistic_network_by_position({8,8},F).get_item_count('space-science-pack'))"), flush=True)
