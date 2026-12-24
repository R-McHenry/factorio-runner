local p for _,q in pairs(game.forces.player.platforms) do p=q end local s=p.surface local n=0 local S,C=%d,%d
-- limits a player sets by hand on the crushers' hands: sulfur may pile up beside the carbon it comes with, and carbon carried from Nauvis is kept as fuel for the inner legs
local NEW={["sulfur<"]=S,["carbon<"]=C,["carbon>"]=C-1}
for _,e in pairs(s.find_entities_filtered{type="inserter"}) do local c=e.get_control_behavior() if c and c.connect_to_logistic_network then local q=c.logistic_condition local v=q.first_signal and NEW[q.first_signal.name..q.comparator] if v then q.constant=v c.logistic_condition=q n=n+1 end end end
rcon.print("changed "..n)
