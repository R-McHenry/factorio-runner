-- the crusher's returned chunk rides a two-cell belt and is handed back into the crusher
local s for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then s=p.surface end end
for _,x in pairs{7.5,8.5} do s.create_entity{name='entity-ghost',inner_name='transport-belt',position={x,6.5},direction=defines.direction.east,force='player'} end
s.create_entity{name='entity-ghost',inner_name='inserter',position={8.5,7.5},direction=defines.direction.north,force='player'}
rcon.print('ghosts '..#s.find_entities_filtered{type='entity-ghost'})
