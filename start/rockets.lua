-- a player's setting on the four hands that take rockets from the works: make them only below this stock
local N=%d local p for _,q in pairs(game.forces.player.platforms) do p=q end local n=0
for _,e in pairs(p.surface.find_entities_filtered{type="inserter"}) do local c=e.get_control_behavior() if c and c.connect_to_logistic_network then local q=c.logistic_condition if q.first_signal and q.first_signal.name=="explosive-rocket" and q.comparator=="<" then q.constant=N c.logistic_condition=q n=n+1 end end end
if N>=2000 then for _,e in pairs(p.surface.find_entities_filtered{type="inserter"}) do local c=e.get_control_behavior() if c and c.connect_to_logistic_network then local q=c.logistic_condition if q.first_signal and q.first_signal.name=="railgun-ammo" and q.comparator=="<" then q.constant=450 c.logistic_condition=q end end end end      -- on the last leg a deeper store of rounds
rcon.print("rockets below "..N..": "..n.." hands")
