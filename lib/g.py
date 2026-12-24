"""The run's game: attach, look, run time, orders.  python challenge/lib/g.py run 10 | stock | lua '...' | map x0 y0 x1 y1 [step]"""
import sys, os, json
os.chdir('/home/runner/factorio-toolkit'); sys.path[:0] = ['challenge/lib', '.']
from fk.planner import game as pg
def main(folder='.game/main'): return pg.attach(folder)
WATCH = """local s=game.surfaces.nauvis local low,n=0,0 for _,e in pairs(s.find_entities_filtered{name='roboport',force='player'}) do n=n+1 if e.energy<5e6 then low=low+1 end end
local lost,names=0,'' for k,v in pairs(game.forces.player.get_kill_count_statistics(s).output_counts) do if not k:find('robot') and not k:find('turret') then lost=lost+v end end rcon.print(low..' '..n..' '..lost)"""
_lost = None
def run(g, minutes, wait=600, stop=True):
    """time passes, three minutes a step: it ends the program when the power is gone or things of the base are being killed"""
    global _lost; stop = stop and not os.environ.get("NOSTOP")
    end = g.tick() + int(minutes*3600)
    while True:
        low, n, lost = map(int, g.lua(WATCH).split())
        if _lost is not None and lost > _lost: print(f'!!! {lost-_lost} things of the base killed', flush=True)
        if stop and (low > n*.4 or _lost is not None and lost > _lost+40): print(f'!!! STOPPED: {low} of {n} roboports without power, lost {lost} in all', flush=True); sys.exit(3)
        _lost = lost; t = g.tick()
        if t >= end: return t
        g.run_to(min(end, t+3600), wait_s=wait)
        import park; o = park.park(g)
        if o and os.environ.get('SAY'): print(o)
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
def recipe(g, x, y, rec, lim=None):
    """a machine's recipe set, as at its window; what was in it goes to a storage chest. The limit of the hand that empties it follows."""
    return g.lua(f"""local s=game.surfaces.nauvis local e=s.find_entities_filtered{{position={{{x}+.5,{y}+.5}},type='assembling-machine'}}[1]
if not e then local h=s.find_entities_filtered{{position={{{x}+.5,{y}+.5}},ghost_type='assembling-machine'}}[1] if h then h.set_recipe('{rec}') rcon.print('ghost {rec}') else rcon.print('no machine at {x},{y}') end return end
local back=e.set_recipe('{rec}') local c=s.find_entities_filtered{{name='storage-chest',force='player'}}
for _,i in pairs(back) do for _,k in pairs(c) do local n=k.insert(i) i.count=i.count-n if i.count<1 then break end end end
local L={lim or 0}
for _,h in pairs(s.find_entities_filtered{{area={{{{e.position.x-3,e.position.y-3}},{{e.position.x+3,e.position.y+3}}}},type='inserter'}}) do if h.pickup_target==e then
 local c=h.get_or_create_control_behavior() if L>0 then c.connect_to_logistic_network=true c.logistic_condition={{first_signal={{type='item',name=prototypes.recipe['{rec}'].main_product and prototypes.recipe['{rec}'].main_product.name or '{rec}'}},comparator='<',constant=L}} else c.connect_to_logistic_network=false end end end
local want={{}} for _,i in pairs(prototypes.recipe['{rec}'].ingredients) do want[i.name]=true end
for _,h in pairs(s.find_entities_filtered{{area={{{{e.position.x-3,e.position.y-3}},{{e.position.x+3,e.position.y+3}}}},type='inserter'}}) do
 if h.drop_target==e and h.held_stack.valid_for_read and not want[h.held_stack.name] then local n=h.pickup_target and h.pickup_target.insert{{name=h.held_stack.name,count=h.held_stack.count}} or 0
  if n==h.held_stack.count then h.held_stack.clear() end end end   -- a wrong item in the hand goes back where it came from (a player takes the hand up and puts it down again)
rcon.print('{rec} at {x},{y}')""").strip()
def flows(g, *items, minutes=10):
    """made and used a minute, over the last ten minutes"""
    t = ','.join(f"'{i}'" for i in items)
    return g.lua("local f=game.forces.player.get_item_production_statistics('nauvis') local o={} for _,i in ipairs{%s} do local a=f.get_flow_count{name=i,category='input',precision_index=defines.flow_precision_index.ten_minutes,count=false} local b=f.get_flow_count{name=i,category='output',precision_index=defines.flow_precision_index.ten_minutes,count=false} o[#o+1]=string.format('%%s +%%.0f -%%.0f',i,a,b) end rcon.print(table.concat(o,' | '))" % t).strip()
def decon(g, x0, y0, x1, y1, names=None):
    """what stands in the cells x0..x1, y0..y1 ordered out (names: only these)"""
    f = ",name={%s}" % ','.join(f"'{n}'" for n in names) if names else ''
    return g.lua(f"local n=0 for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{{area={{{{{x0}+.1,{y0}+.1}},{{{x1}+.9,{y1}+.9}}}},force='player'{f}}}) do if e.name=='entity-ghost' then e.destroy() n=n+1 elseif e.order_deconstruction('player') then n=n+1 end end rcon.print('ordered out '..n)").strip()
def ask(g, x, y, **req):
    """a requester chest's list, whole"""
    t = ','.join(f"{{'{k.replace('_','-')}',{v}}}" for k, v in req.items())
    return g.lua(f"""local e=game.surfaces.nauvis.find_entities_filtered{{position={{{x}+.5,{y}+.5}},name='requester-chest'}}[1] local p=e.get_requester_point() local s=p.get_section(1) for i=1,s.filters_count do s.clear_slot(i) end
for i,r in ipairs{{{t}}} do s.set_slot(i,{{value={{type='item',name=r[1],quality='normal',comparator='='}},min=r[2]}}) end rcon.print('asked')""").strip()
def research(g, *t):
    return g.lua("local o={} for _,n in ipairs{%s} do o[#o+1]=n..'='..tostring(game.forces.player.add_research(n)) end rcon.print(table.concat(o,' '))" % ','.join(f"'{x}'" for x in t))
if __name__ == '__main__':
    g = main(); c, a = sys.argv[1], sys.argv[2:]
    if c == 'run': run(g, float(a[0])); print(stock(g))
    elif c == 'stock': print(stock(g))
    elif c == 'lua': print(g.lua(a[0]))
    elif c == 'map': print(show(g, *map(int, a)))
    elif c == 'save': print(g.save(a[0]))
    elif c == 'load': g.load(a[0]); print(stock(g))
