-- on=NAME: floor tiles a hub holds but does not lay: each tile ghost becomes floor for one foundation taken out of the hub. Nothing is made: one item, one tile.
local p for _,q in pairs(game.forces.player.platforms) do if q.name==ARGS.kv.on then p=q end end
if not p then return rcon.print("no platform") end
local s,inv=p.surface,p.hub.get_inventory(defines.inventory.hub_main) local n=0
for _,g in pairs(s.find_entities_filtered{type="tile-ghost"}) do if g.valid and g.ghost_name=="space-platform-foundation" and inv.get_item_count("space-platform-foundation")>0 then
 local x,y=math.floor(g.position.x),math.floor(g.position.y)
 s.set_tiles({{name="space-platform-foundation",position={x,y}}},true,false,true,true)
 if s.get_tile(x,y).name=="space-platform-foundation" then inv.remove{name="space-platform-foundation",count=1} n=n+1 if g.valid then g.destroy() end end end end
rcon.print("laid "..n.." left "..#s.find_entities_filtered{type="tile-ghost"}.." in the hub "..inv.get_item_count("space-platform-foundation"))
