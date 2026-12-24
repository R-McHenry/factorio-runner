-- what lies on the ground round the spider, ordered picked up
local e=game.surfaces.gleba.find_entities_filtered{name="spidertron"}[1] local t={} for _,i in pairs(e.surface.find_entities_filtered{type="item-entity",position=e.position,radius=30}) do t[i.stack.name]=(t[i.stack.name] or 0)+i.stack.count i.order_deconstruction(e.force) end
rcon.print("on the ground: "..serpent.line(t).."; foes within 40: "..e.surface.count_entities_filtered{force="enemy",position=e.position,radius=40})
