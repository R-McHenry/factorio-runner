-- each roboport network: ports, construction robots idle/all, logistic idle/all
local out={}
for _,l in pairs(game.forces.player.logistic_networks) do for _,n in pairs(l) do
 local c=n.cells[1] local p=c and c.owner.position or {x=0,y=0}
 out[#out+1]=string.format("%d,%d cells %d con %d/%d log %d/%d",p.x,p.y,#n.cells,n.available_construction_robots,n.all_construction_robots,n.available_logistic_robots,n.all_logistic_robots) end end
rcon.print(table.concat(out,"\n"))
