-- bench only: drop the item requests that can no longer be served
for _,p in pairs(game.surfaces.vulcanus.find_entities_filtered{type="item-request-proxy"}) do p.destroy() end
rcon.print("cleared")
