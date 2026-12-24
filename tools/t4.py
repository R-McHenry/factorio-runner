from run import *
r=Run("b4")
g=r.g
r.fkp("plant.fkp"); r.lay("grid","bench3","hearth"); r.recipe(3,"stone-furnace")
for i in range(16):
    g.run(.33)
    print(r.g.lua("""local S=game.surfaces.nauvis local p=S.find_entity('roboport',{8,8}) local a=S.find_entity('assembling-machine-1',{-12.5,23.5}) local n=game.forces.player.logistic_networks.nauvis[1]
 local rq=S.find_entity('requester-chest',{-15.5,22.5}) local h=S.find_entities_filtered{name='nuclear-reactor'}[1]
 rcon.print(string.format('%.2f', game.tick/3600)..' port e '..math.floor(p.energy/1e6)..' cons '..n.available_construction_robots..'/'..n.all_construction_robots..' log '..n.available_logistic_robots..'/'..n.all_logistic_robots..' am '..(a and a.status..' e'..math.floor(a.energy) or 'none')..' daytime '..string.format('%.2f',S.daytime)..' rq '..(rq and serpent.line(rq.get_inventory(1).get_contents()) or '-')..' heat '..(h and math.floor(h.temperature) or 0)..' ghosts '..S.count_entities_filtered{type='entity-ghost'}..' charging '..p.logistic_cell.charging_robot_count..' waiting '..p.logistic_cell.to_charge_robot_count)""").replace(', quality = "normal"',''))
