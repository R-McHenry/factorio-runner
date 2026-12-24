"""What still has to go up, load by load (star.json); each time the rocket stands ready and a load is in stock, robots load it and it flies."""
import cargo, json, os, sys
from cluster import *; from g import *
F='challenge/star.json'
LOADS=[{'asteroid-collector':2,'crusher':3,'solar-panel':6,'inserter':14,'medium-electric-pole':5},{'space-platform-foundation':38,'fast-inserter':1,'medium-electric-pole':1,'assembling-machine-2':2,'electric-furnace':1,'solar-panel':3}]
def step(g):
    T=json.load(open(F)) if os.path.exists(F) else LOADS
    if not T: return 'nothing to fly'
    st=int(g.lua("rcon.print(game.surfaces.nauvis.find_entities_filtered{name='rocket-silo'}[1].rocket_silo_status)"))
    out=''
    if st!=7: return f'{len(T)} loads left, rocket not ready ({st})'
    for i,l in enumerate(T):
        h=have(g,*l); lack={k:f'{a}/{n}' for (k,n),a in zip(l.items(),h) if a<n}
        if lack: out+=f'load {i} lacks {lack}; '; continue
        cargo.load(g,list(l.items())); run(g,.8); s=cargo.hold(g)
        got=g.lua("local e=game.surfaces.nauvis.find_entities_filtered{name='rocket-silo'}[1] local c=e.get_inventory(defines.inventory.rocket_silo_attached_cargo_unit) local n=0 for _,i in pairs(c.get_contents()) do n=n+i.count end rcon.print(n)")
        if int(got)<sum(l.values()): return f'loading {got} of {sum(l.values())}: {s}'[:300]
        r=cargo.launch(g); T.pop(i); json.dump(T,open(F,'w')); return f'load {l} flew: {r}'
    return out
if __name__=='__main__':
    os.environ['NOSTOP']='1'; print(step(main()))
