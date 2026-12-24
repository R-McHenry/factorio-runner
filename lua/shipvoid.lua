-- the crusher's returned chunk is thrown overboard: the floor under the hand's drop at 7,6 is taken up (an item lay there and stopped the fuel)
local s for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then s=p.surface end end
for _,e in pairs(s.find_entities_filtered{type='item-entity'}) do rcon.print('item '..e.stack.name..' '..e.position.x..','..e.position.y..' '..tostring(e.order_deconstruction('player'))) end
rcon.print(tostring(s.get_tile(7,6).order_deconstruction('player')))
