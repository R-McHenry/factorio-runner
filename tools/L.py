import sys; sys.path.insert(0,'/home/runner/factorio-toolkit')
from fk.api import attach_planner
import os
g=attach_planner(os.environ.get('F','/home/runner/factorio-toolkit/.game/main'))
print(g.lua(sys.stdin.read()))
