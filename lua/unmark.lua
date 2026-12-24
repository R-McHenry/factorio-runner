-- the spider stood in a box ordered out and was marked with it: takes the mark off, as a deconstruction planner's shift-click does
for _, e in pairs(game.surfaces.vulcanus.find_entities_filtered{type = 'spider-vehicle'}) do if e.to_be_deconstructed() then e.cancel_deconstruction(e.force) rcon.print('unmarked') end rcon.print('active ' .. tostring(e.active)) end
