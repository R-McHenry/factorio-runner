-- reading only: which pieces of a layout the ground refuses. ARGS: lines NAME,X,Y,DIR (cells as in a .fkp)
local s = game.surfaces.vulcanus local bad = 0
for _, w in ipairs(ARGS.words) do local n, x, y, d = w:match('([^,]+),(-?%d+),(-?%d+),(%d+)') x, y, d = tonumber(x), tonumber(y), tonumber(d)
  local p = prototypes.entity[n] local tw, th = p.tile_width, p.tile_height if d == 4 or d == 12 then tw, th = th, tw end
  local pos = {x + (tw % 2) / 2, y + (th % 2) / 2}
  s.request_to_generate_chunks(pos, 1) s.force_generate_chunk_requests()
  if not s.can_place_entity{name = n, position = pos, direction = d, force = 'player', build_check_type = defines.build_check_type.manual_ghost} then bad = bad + 1 rcon.print('REFUSED ' .. w) end end
rcon.print('refused ' .. bad .. ' of ' .. #ARGS.words)
