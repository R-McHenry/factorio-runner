-- one more hand on the ship: iron plates out of the hub into the magazine maker
local s for _,p in pairs(game.forces.player.platforms) do if p.name=='ship' then s=p.surface end end
local ok=s.can_place_entity{name='inserter',position={4.5,2.5},direction=12,force='player'} rcon.print(tostring(ok))
for _,e in pairs(s.find_entities_filtered{area={{4,-1},{8,3}}}) do rcon.print(e.name..' '..e.position.x..','..e.position.y..' '..e.direction) end
if ARGS.kv.go then s.create_entity{name='entity-ghost',inner_name='inserter',position={4.5,2.5},direction=12,force='player',use_filters=true,filters={{index=1,name='iron-plate',quality='normal',comparator='='}}} end
