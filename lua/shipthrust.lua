-- thrusters=1: the west thruster is taken down (a slower ship meets fewer asteroids at once); thrusters=2: asked for again
local s for _, p in pairs(game.forces.player.platforms) do if p.name == "ship" then s = p.surface end end
if ARGS.kv.thrusters == "1" then for _, e in pairs(s.find_entities_filtered{name = "thruster"}) do if e.position.x < 0 then e.order_deconstruction("player") end end
else s.create_entity{name = "entity-ghost", inner_name = "thruster", position = {-5, 20.5}, force = "player"} end
rcon.print("thrusters " .. s.count_entities_filtered{name = "thruster"})
