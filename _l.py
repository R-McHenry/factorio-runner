from s17_order import *
r=Run(log=False)
print(r.lua("local o={} for _,n in pairs{"+",".join(repr(x) for x in LEARN17+["worker-robots-storage-2","worker-robots-speed-3","research-speed-5","advanced-oil-processing"])+"} do local t=game.forces.player.technologies[n] o[#o+1]=n..' '..(t and (tostring(t.researched)..' '..t.research_unit_count) or 'NIL') if t then for _,i in pairs(t.research_unit_ingredients) do o[#o]=o[#o]..' '..i.name:sub(1,5) end end end rcon.print(table.concat(o,'\\n'))"))
