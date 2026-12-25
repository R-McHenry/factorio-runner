-- carry orders at x,y ... on Vulcanus taken back
local n=0 for _,w in ipairs(ARGS.words) do local x,y=w:match('(-?[%d.]+),(-?[%d.]+)') for _,e in pairs(game.surfaces.vulcanus.find_entities_filtered{name='item-request-proxy',position={tonumber(x),tonumber(y)},radius=0.6}) do e.destroy() n=n+1 end end rcon.print(n..' taken back')
