-- the kit's spidertron walks clear of the base (remote control), so its own robots stop taking parts into its trunk
local sp = game.surfaces.nauvis.find_entities_filtered{name = 'spidertron'}[1]
sp.autopilot_destination = {110, -60}
rcon.print('spider goes to 110,-60')
