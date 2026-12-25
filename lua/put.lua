-- a ghost at a place, others of that name (ghosts only) taken away with only=1: on= name= at=x,y [recipe=] [only=1]
local kv=ARGS.kv local s=game.surfaces[kv.on] if kv.only then for _,g in pairs(s.find_entities_filtered{name="entity-ghost",ghost_name=kv.name}) do g.destroy() end end
local x,y=kv.at:match("([^,]+),([^,]+)") local p={tonumber(x),tonumber(y)} if not s.can_place_entity{name=kv.name,position=p,force="player"} then rcon.print("does not fit") return end
local g=s.create_entity{name="entity-ghost",inner_name=kv.name,position=p,recipe=kv.recipe,force="player",direction=kv.dir and tonumber(kv.dir) or nil} rcon.print(g and g.ghost_name.."@"..g.position.x..","..g.position.y or "no")
