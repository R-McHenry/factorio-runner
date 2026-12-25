"""Provider and requester chests that no roboport reaches (they look like the others and nothing warns)."""
from g import *
g=main(); print(g.lua("""local s=game.surfaces.nauvis local miss={} for _,c in pairs(s.find_entities_filtered{name={'passive-provider-chest','requester-chest'}}) do if not s.find_logistic_network_by_position(c.position,'player') then local i=c.get_inventory(1).get_contents()[1] miss[#miss+1]=c.name:sub(1,4)..math.floor(c.position.x)..','..math.floor(c.position.y)..(i and ' '..i.name..' '..i.count or '') end end rcon.print(table.concat(miss,' | '))"""))
