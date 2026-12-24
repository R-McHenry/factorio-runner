"""The silo: rockets loaded by construction robots through item requests on the cargo, never by a logistic robot."""
from ship import *
from bench import load
class Silo:
    INV='rocket_silo_attached_cargo_unit'
    def __init__(s,g,x,y): s.g=g; s.x=x; s.y=y        # any tile of it
    def lua(s,c): return s.g.lua(f"local si=s.find_entities_filtered{{name='rocket-silo',position={{{s.x}+0.5,{s.y}+0.5}}}}[1] local ca=si.get_inventory(defines.inventory.{s.INV}) "+c)
    def ready(s): return s.lua("rcon.print(tostring(si.rocket_silo_status==defines.rocket_silo_status.rocket_ready)..' '..si.rocket_parts)").split()
    def cargo(s): return dict(json.loads(s.lua("local o={} if ca then for _,q in pairs(ca.get_contents()) do o[q.name]=q.count end end rcon.print(helpers.table_to_json({c=o}))"))['c'] or {})
    def wait(s,idle=None,limit=7200):
        t=0
        while t<limit:
            r,p=s.ready()
            if r=='true': return True
            s.g.run(15); t+=15; idle and idle()
        s.g.say('no rocket after',limit,'s; parts',p); return False
    def fill(s,items,idle=None,limit=900):
        k=0
        for i,n in items.items():
            while n>0: m=min(n,STACK[i]); z=s.g.carry(i,m,s.x,s.y,inv=s.INV,name='rocket-silo',slot=k); n-=m; k+=1
        t=0
        while t<limit:
            s.g.run(5); t+=5; idle and idle(); c=s.cargo()
            if all(c.get(i,0)>=n for i,n in items.items()): return True
        s.g.say('cargo wanted',items,'has',s.cargo()); return False
    def send(s,name):
        """to the hub of the platform overhead"""
        a=s.lua(f"local h for _,p in pairs(f.platforms) do if p.valid and p.name=='{name}' then h=p.hub end end rcon.print(tostring(si.launch_rocket({{type=defines.cargo_destination.station,station=h}})))")
        s.g.say('launch',name,a); s.g.run(45); return a=='true'
    def found(s,name):
        """the starter pack in the cargo becomes the platform (as the toolkit's platform.lua does it: the pack is spent, the rocket flies)"""
        code='\n'.join(l for l in open(ROOT+'/fk/library/platform.lua').read().split('\n') if not l.strip().startswith('--'))
        import re; code=re.sub(r'\s--\s.*','',code)
        for w,kv in ((['create'],{'name':name}),(['launch'],{'name':name,'x':str(s.x),'y':str(s.y)})):
            a=s.g.lua("ARGS={words={"+','.join(f"'{q}'" for q in w)+"},kv={"+','.join(f"{k}='{v}'" for k,v in kv.items())+"}} "+code); s.g.say(a[:300])
        s.g.run(60)
