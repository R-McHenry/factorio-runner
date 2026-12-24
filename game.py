"""The game side: a run in a folder driven by build orders only (ghosts, deconstruction orders, item requests, recipes, research)."""
import json, os, sys, time, subprocess
from fac import *
from fk.game import link
class Game:
    def __init__(g,folder,log=None):
        g.folder=os.path.abspath(folder); g.connect(); g.t0=time.time(); g.name=os.path.basename(g.folder)
    def connect(g):
        p=g.folder+'/planner'; st=json.load(open(p+'/state.json')); g.r=link.Rcon('127.0.0.1',st['rcon_port'],open(p+'/rcon.pw').read().strip(),timeout=300)
        g.lua("game.tick_paused=true game.speed=1000 game.forces.player.friendly_fire=false")
    def lua(g,c):
        if '--' in c: raise ValueError('comment in lua')
        a=g.r.command('/sc local s=game.surfaces.nauvis local f=game.forces.player '+' '.join(c.split('\n')))
        if 'Cannot execute' in a or 'Error' in a[:60]: raise RuntimeError(a[:600]+' :: '+c[:300])
        return a.strip()
    def js(g,c): return json.loads(g.lua(c))
    @property
    def tick(g): return int(g.lua('rcon.print(game.tick)'))
    def clock(g):
        t=g.tick//60; return f'{t//3600}:{t//60%60:02d}:{t%60:02d}'
    def run(g,sec):
        t=g.tick+int(sec*60); g.lua(f'game.tick_paused=true game.ticks_to_run={int(sec*60)}')
        w=.004
        while g.tick<t: time.sleep(w); w=min(.1,w*1.3)
    def say(g,*a): print(f'[{g.clock()} | {time.time()-g.t0:5.0f}s]',*a,flush=True)
    def save(g,n): subprocess.run([sys.executable,'-m','fk','sim','save',n,'--folder',g.folder],cwd=ROOT,check=True,stdout=subprocess.DEVNULL); g.say('saved',n)
    # ---- building
    def build(g,ents,surface='nauvis'):
        """Ghosts of the entities (poles one by one, so that they wire themselves), and trees and rocks under them ordered out."""
        ps=[e for e in ents if e['n'] in SUPPLY]; es=[e for e in ents if e['n'] not in SUPPLY]
        def ser(e,i):
            q={'entity_number':i,'name':e['n'],'position':{'x':e['x'],'y':e['y']},'direction':e['d']}
            for k,v in e.items():
                if k not in('n','x','y','d','t','wire','items','isle'): q[k]=v
            if 'items' in e: q['items']=e['items']
            return q
        bad=[]
        for i in range(0,len(es),400):
            part=[ser(e,j+1) for j,e in enumerate(es[i:i+400])]
            a=g.lua(f"local s=game.surfaces['{surface}'] local inv=game.create_inventory(1) inv.insert('blueprint') local b=inv[1] local es=helpers.json_to_table([==[{json.dumps(part)}]==]) "
              "b.set_blueprint_entities(es) b.blueprint_snap_to_grid={x=1,y=1} b.blueprint_absolute_snapping=true "
              "local n=b.build_blueprint{surface=s,force=f,position={0,0},build_mode=defines.build_mode.forced,skip_fog_of_war=false} rcon.print(#n) inv.destroy()")
        for i in range(0,len(ps),300):
            t=';'.join(f"{e['n']},{e['x']},{e['y']}" for e in ps[i:i+300])
            g.lua(f"local s=game.surfaces['{surface}'] for n,x,y in ('{t};'):gmatch('([^,;]+),([^,;]+),([^,;]+);') do x,y=tonumber(x),tonumber(y) if not s.find_entity(n,{{x,y}}) then "
              "local w=prototypes.entity[n].tile_width/2-0.05 for _,t in pairs(s.find_entities_filtered{area={{x-w,y-w},{x+w,y+w}},type={'tree','simple-entity','cliff'}}) do t.order_deconstruction(f) end "
              "s.create_entity{name='entity-ghost',inner_name=n,position={x,y},force=f} end end")
        miss=g.check(ents,surface)
        if miss: g.say('NOT PLACED',len(miss),miss[:10])
        return miss
    def check(g,ents,surface='nauvis',real=False):
        """entities of the drawing that stand neither as themselves nor as a ghost"""
        out=[]
        for i in range(0,len(ents),1500):
            t=';'.join(f"{e['n']},{e['x']},{e['y']},{e['d']}" for e in ents[i:i+1500])
            a=g.lua(f"local s=game.surfaces['{surface}'] local o={{}} for n,x,y,d in ('{t};'):gmatch('([^,;]+),([^,;]+),([^,;]+),([^,;]+);') do local p={{tonumber(x),tonumber(y)}} local e=s.find_entity(n,p) or ({'false' if real else 'true'} and s.find_entities_filtered{{ghost_name=n,position=p}}[1]) if not e then o[#o+1]=n..'@'..x..','..y end end rcon.print(table.concat(o,';'))")
            out+=[z for z in a.split(';') if z]
        return out
    def ghosts(g,surface='nauvis'):
        return g.js(f"local s=game.surfaces['{surface}'] local c={{}} for _,e in pairs(s.find_entities_filtered{{type={{'entity-ghost','tile-ghost'}},force=f}}) do c[e.ghost_name]=(c[e.ghost_name] or 0)+1 end rcon.print(helpers.table_to_json({{c=c}}))")['c'] or {}
    def orders(g): return int(g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{to_be_deconstructed=true}) do n=n+1 end for _,e in pairs(s.find_entities_filtered{type='item-request-proxy'}) do n=n+1 end rcon.print(n)"))
    def stock(g):
        return dict(g.js("local h=s.find_entity('roboport',{8,8}) or s.find_entities_filtered{name='roboport',force=f}[1] local home=h and h.logistic_network local o={} for _,n in pairs(f.logistic_networks['nauvis'] or {}) do if n.cells[1].owner.type=='roboport' and n==home then for _,q in pairs(n.get_contents()) do o[q.name]=(o[q.name] or 0)+q.count end end end rcon.print(helpers.table_to_json({c=o}))")['c'] or {})
    def owed(g):
        '''what item requests still wait for'''
        return dict(g.js("local o={} for _,p in pairs(s.find_entities_filtered{type='item-request-proxy'}) do for _,q in pairs(p.item_requests) do o[q.name]=(o[q.name] or 0)+q.count end end rcon.print(helpers.table_to_json({c=o}))")['c'] or {})
    def short(g):
        gh=g.ghosts(); st=g.stock(); need={}
        for k,v in gh.items(): i=SIZE.get(k,[0,0,0,k])[3]; need[i]=need.get(i,0)+v
        return {k:(v,st.get(k,0)) for k,v in need.items() if st.get(k,0)<v}
    def wait(g,sec=600,step=5,quiet=False,what=None):
        """until no ghost is left (or what() holds)"""
        t=0
        while t<sec:
            g.run(step); t+=step
            if what:
                if what(): return True
            elif not g.ghosts() : return True
            step=min(step*1.3,30)
        if not quiet: g.say('still waiting:',g.short() or g.ghosts())
        return False
    def decon(g,x0,y0,x1,y1,names=None):
        nm=',name={'+','.join(f"'{n}'" for n in names)+'}' if names else ''
        return g.lua(f"local n=0 for _,e in pairs(s.find_entities_filtered{{area={{{{{x0},{y0}}},{{{x1+1},{y1+1}}}}},force=f{nm}}}) do if e.type=='entity-ghost' then e.destroy() else if e.order_deconstruction(f) then n=n+1 end end end rcon.print(n)")
    def recipe(g,x,y,r): return g.lua(f"local e=s.find_entities_filtered{{position={{{x}+0.5,{y}+0.5}},type={{'assembling-machine','furnace'}}}}[1] e.set_recipe('{r}') rcon.print(e.name)")
    def carry(g,item,n,x,y,way='in',inv=None,slot=None,name=None):
        """a robot brings items into what stands on the tile, or takes them out: the game's own item request"""
        code=open(ROOT+'/fk/game/lua/carry.lua').read(); code='\n'.join(l for l in code.split('\n') if not l.strip().startswith('--'))
        q=lambda v:'nil' if v is None else f"'{v}'" if isinstance(v,str) else str(v)
        for k,v in dict(SURFACE='nauvis',FORCE='player',ITEM=item,N=n,WAY=way,X=x,Y=y,NAME=name,INV=inv,SLOT=slot).items(): code=code.replace(f'@{k}@',q(v))
        return json.loads(g.lua(code))
    def research(g,*t): g.lua("".join(f"f.add_research('{x}') " for x in t))
    def queue(g): return g.js("local q={} for _,t in pairs(f.research_queue) do q[#q+1]=t.name end rcon.print(helpers.table_to_json({q=q,p=f.research_progress}))")
    def done(g,t): return g.lua(f"rcon.print(tostring(f.technologies['{t}'].researched))")=='true'
    def flow(g,items,surface='nauvis',win='one_minute'):
        """made and used a minute"""
        l=','.join(f"'{i}'" for i in items)
        return g.js(f"local o={{}} local a=f.get_item_production_statistics('{surface}') local b=f.get_fluid_production_statistics('{surface}') for _,n in pairs{{{l}}} do local q=prototypes.item[n] and a or b o[n]={{math.floor(q.get_flow_count{{name=n,category='input',precision_index=defines.flow_precision_index.{win}}}*10)/10,math.floor(q.get_flow_count{{name=n,category='output',precision_index=defines.flow_precision_index.{win}}}*10)/10}} end rcon.print(helpers.table_to_json(o))")
    def status(g,box=None,surface='nauvis'):
        a=f'area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}},' if box else ''
        return g.js(f"local s=game.surfaces['{surface}'] local names={{}} for k,v in pairs(defines.entity_status) do names[v]=k end local o={{}} for _,e in pairs(s.find_entities_filtered{{{a}force=f}}) do if e.status and e.type~='inserter' and e.type~='roboport' and e.type~='electric-pole' then local r='' if e.type=='assembling-machine' then local q=e.get_recipe() r=q and ':'..q.name or '' end local k=e.name..r..' '..(names[e.status] or '?') o[k]=(o[k] or 0)+1 end end rcon.print(helpers.table_to_json(o))")
    def robots(g): return g.lua("local n=f.logistic_networks.nauvis local o='' for _,k in pairs(n or {}) do o=o..k.available_construction_robots..'/'..k.all_construction_robots..' construction '..k.all_logistic_robots..' logistic; ' end rcon.print(o)")
    def power(g):
        """megawatts used, and coal and solid fuel lying before the boilers"""
        return g.lua("local p=s.find_entities_filtered{type='electric-pole',position={8,8},radius=20}[1] local z=p.electric_network_statistics local a=0 for k in pairs(z.input_counts) do a=a+z.get_flow_count{name=k,category='input',precision_index=defines.flow_precision_index.one_minute} end local c,n=0,0 for _,e in pairs(s.find_entities_filtered{name='boiler',force=f}) do c=c+e.get_fuel_inventory().get_item_count() n=n+1 end local e=s.find_entity('roboport',{8,8}) rcon.print(math.floor(a*60/1e5)/10 ..'MW fuel '..c..'/'..n..' port '..math.floor(e.energy/1e6))")
