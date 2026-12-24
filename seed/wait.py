"""python wait.py TECH|- MINUTES : time moves, the research list kept full and the robot maker on whichever kind is wanted"""
from cluster import *; from g import *; import sys
g = main(); t, lim = sys.argv[1], float(sys.argv[2]); last = [None]
def c():
    queue(g)
    a, b = map(int, g.lua("local a,b=0,0 for _,n in pairs(game.forces.player.logistic_networks.nauvis) do a=a+n.all_construction_robots b=b+n.all_logistic_robots end rcon.print(a..' '..b)").split())
    if known(g, 'logistic-robotics'):
        want = 'construction-robot' if a < min(400, 60 + b*.6) else 'logistic-robot'
        if want != last[0]: recipe(g, 17, -43, want); last[0] = want
    return known(g, t) if t != '-' else False
until(g, c, lim, 4); print(stock(g)); print(flows(g,'electronic-circuit','advanced-circuit','chemical-science-pack','iron-plate','copper-plate','flying-robot-frame','transport-belt'))
