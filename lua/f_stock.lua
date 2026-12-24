-- BENCH ONLY (free): robots for Fulgora's ports
local s=game.surfaces.fulgora for i,r in pairs(s.find_entities_filtered{type='roboport'}) do r.insert{name='logistic-robot',count=50} r.insert{name='construction-robot',count=20} end rcon.print('stocked')
