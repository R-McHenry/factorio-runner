local c=game.surfaces.fulgora.find_entities_filtered{name='requester-chest',limit=1}[1] rcon.print(tostring(c.request_from_buffers))
