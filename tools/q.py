"""q.py FOLDER LUA...: run Lua in a bench (S = nauvis, F = player)"""
import sys
from g import G
f,_,sv=sys.argv[1].partition(':')
g=G(f,save=sv or None)
print(g.lua("local S=game.surfaces.nauvis local F=game.forces.player local P=function(...) local o={} for i,v in ipairs{...} do o[i]=type(v)=='table' and serpent.line(v) or tostring(v) end rcon.print(table.concat(o,' ')) end "+" ".join(sys.argv[2:])))
