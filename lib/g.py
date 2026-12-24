"""The run's game: attach, look, run time, orders.  python challenge/lib/g.py run 10 | stock | lua '...' | map x0 y0 x1 y1 [step]"""
import sys, os, json
os.chdir('/home/runner/factorio-toolkit'); sys.path[:0] = ['challenge/lib', '.']
from fk.planner import game as pg
def main(folder='.game/main'): return pg.attach(folder)
def run(g, minutes, wait=600): return g.run_to(g.tick() + int(minutes*3600), wait_s=wait)
MAP = """local s=game.surfaces['%s'] local st=%d local L={}
local R={['iron-ore']='i',['copper-ore']='c',coal='k',stone='s',['uranium-ore']='u',['crude-oil']='o'}
for y=%d,%d,st do local r='' for x=%d,%d,st do local a={{x,y},{x+st,y+st}} local c='.'
 local b=s.find_entities_filtered{area={{x+.1,y+.1},{x+st-.1,y+st-.1}},force='player',limit=1}[1]
 local t=s.find_entities_filtered{area=a,type='resource',limit=1}[1]
 if b then c=b.name=='entity-ghost' and '?' or '#' elseif t then c=R[t.name]
 elseif s.count_entities_filtered{area=a,type={'unit-spawner','turret'}}>0 then c='N'
 elseif s.count_tiles_filtered{area=a,collision_mask='water_tile'}>0 then c='~' end r=r..c end L[#L+1]=string.format('%%5d ',y)..r end
rcon.print(table.concat(L,'\\n'))"""
def show(g, x0, y0, x1, y1, st=1, surface='nauvis'): return g.lua(MAP % (surface, st, y0, y1-1, x0, x1-1))
STOCK = """local T={} for _,n in pairs(game.forces.player.logistic_networks.nauvis or {}) do for _,c in pairs(n.get_contents()) do T[c.name]=(T[c.name] or 0)+c.count end
 rcon.print('net ports '..#n.cells..' con '..n.available_construction_robots..'/'..n.all_construction_robots..' log '..n.available_logistic_robots..'/'..n.all_logistic_robots) end
local G={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{name='entity-ghost'}) do G[e.ghost_name]=(G[e.ghost_name] or 0)+1 end
local a,b={},{} for k,v in pairs(T) do a[#a+1]=k..'='..v end for k,v in pairs(G) do b[#b+1]=k..'='..v end table.sort(a) table.sort(b)
rcon.print('tick '..game.tick..' = '..string.format('%.2f',game.tick/216000)..' h') rcon.print('STOCK '..table.concat(a,' ')) rcon.print('GHOSTS '..table.concat(b,' '))
local r=game.forces.player.current_research rcon.print('RESEARCH '..(r and r.name..' '..string.format('%.2f',game.forces.player.research_progress) or 'none')..' queue '..#game.forces.player.research_queue)"""
def stock(g): return g.lua(STOCK)
if __name__ == '__main__':
    g = main(); c, a = sys.argv[1], sys.argv[2:]
    if c == 'run': run(g, float(a[0])); print(stock(g))
    elif c == 'stock': print(stock(g))
    elif c == 'lua': print(g.lua(a[0]))
    elif c == 'map': print(show(g, *map(int, a)))
    elif c == 'save': print(g.save(a[0]))
