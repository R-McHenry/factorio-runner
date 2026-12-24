"""Stage 29: engines for Keel. Three chemical plants in a row under the hub make water, fuel and oxidizer; one thruster; three gun turrets fed from the hub; panels on two wings."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s28_more_trains import *
FL_TILES = [(-3,8,5,8), (5,7,5,7), (-3,9,5,9), (-3,10,5,10), (-3,11,5,11), (-2,12,1,15),      # the engine and its pipes
            (-7,-4,-6,-3), (-7,4,-6,4), (8,4,8,6), (8,-5,10,3), (-11,-5,-9,3), (-8,-2,-8,3)]
OUT = [("solar-panel",-3.5,6.5), ("solar-panel",-.5,6.5), ("solar-panel",2.5,6.5), ("solar-panel",6.5,5.5), ("medium-electric-pole",-2.5,4.5)]
# name, top-left tile, way, recipe, mirrored
FL = [("chemical-plant",-5,5,0,"thruster-fuel",True), ("chemical-plant",-1,5,8,"ice-melting",True), ("chemical-plant",2,5,8,"thruster-oxidizer",False),
      ("inserter",-4,4,0,None,False), ("inserter",0,4,0,None,False), ("inserter",3,4,0,None,False),
      *[("pipe",x,y,0,None,False) for x, y in [(-1,4),(-2,4),(-3,4),(-2,5),(-2,6),(-2,7),(-2,8),(-1,8),(0,8),(1,8),(2,8),(3,8),(4,8), (4,4),(5,4), (-3,11), (5,11),(4,11),(3,11),(2,11)]],
      ("pipe-to-ground",-3,8,0,None,False), ("pipe-to-ground",-3,10,8,None,False), ("pipe-to-ground",5,5,0,None,False), ("pipe-to-ground",5,10,8,None,False),
      ("thruster",-2,11,0,None,False), ("medium-electric-pole",-5,4,0,None,False),
      ("gun-turret",-1,-7,0,None,False), ("inserter",0,-5,8,None,False), ("gun-turret",-7,-4,12,None,False), ("inserter",-5,-4,4,None,False), ("gun-turret",-7,3,12,None,False), ("inserter",-5,3,4,None,False),
      ("solar-panel",6,4,0,None,False), *[("solar-panel",8,y,0,None,False) for y in (-5,-2,1)], *[("solar-panel",-11,y,0,None,False) for y in (-5,-2,1)],
      ("medium-electric-pole",7,-1,0,None,False), ("medium-electric-pole",-8,-2,0,None,False)]
WH2 = {**WH, "chemical-plant":(3,3), "pipe":(1,1), "pipe-to-ground":(1,1), "thruster":(4,5), "gun-turret":(2,2)}
def fl_needs():
    n = {}
    for e in FL: n[e[0]] = n.get(e[0], 0)+1
    n["space-platform-foundation"] = sum((c-a+1)*(d-b+1) for a, b, c, d in FL_TILES); return n
def fl_tiles():
    return lua(PL + "local n=0 " + "".join(f"for x={a},{c} do for y={b},{d} do if s.get_tile(x,y).name~='space-platform-foundation' and #s.find_entities_filtered{{name='tile-ghost',position={{x+.5,y+.5}},radius=.4}}==0 then s.create_entity{{name='tile-ghost',inner_name='space-platform-foundation',position={{x+.5,y+.5}},force=F}} n=n+1 end end end " for a, b, c, d in FL_TILES) + "P(n)")
def fl_out():
    return lua(PL + "local n=0 " + " ".join(f"for _,e in pairs(s.find_entities_filtered{{name='{n}',position={{{x},{y}}},radius=.3}}) do if e.order_deconstruction(F) then n=n+1 end end" for n, x, y in OUT) + " P(n)")
def fl_build():
    out = {}
    for n, x, y, d, r, m in FL:
        w, h = WH2[n]; q = f"{{{x+w/2},{y+h/2}}}"
        a = lua(PL + f"if #s.find_entities_filtered{{name='{n}',position={q},radius=.3}}+#s.find_entities_filtered{{ghost_name='{n}',position={q},radius=.3}}>0 then P('is') return end local ok,g=pcall(function() return s.create_entity{{name='entity-ghost',inner_name='{n}',position={q},direction={d},force=F,mirror={str(m).lower()}" + (f",recipe='{r}'" if r else "") + "} end) " + (f"if ok and g then g.set_recipe('{r}') g.mirroring={str(m).lower()} end " if r else "") + "P(ok and (g and 'ok' or 'no') or tostring(g))")
        out.setdefault(a, []).append((n, x, y))
    return {k: len(v) if k in ("ok", "is") else v for k, v in out.items()}
def fl_hands():
    """what each new hand takes from the hub, and how much each plant holds"""
    H = {(-3.5,4.5):"carbon", (.5,4.5):"ice", (3.5,4.5):"iron-ore", (.5,-4.5):"AMMO", (-4.5,-3.5):"AMMO", (-4.5,3.5):"AMMO"}
    L = ",".join(f"{{{x},{y},{{{','.join(repr(q) for q in (('piercing-rounds-magazine',) if i=='AMMO' else (i,)))}}}}}" for (x, y), i in H.items())
    return lua(PL + f"local n=0 for _,h in pairs{{{L}}} do local e=s.find_entities_filtered{{type='inserter',position={{h[1],h[2]}},radius=.4}}[1] if e then e.use_filters=true for i,f in pairs(h[3]) do e.set_filter(i,f) end n=n+1 end end P(n)")
def both_kinds():
    """turret hands take plain magazines too when the piercing ones run out"""
    return lua(PL + "local n=0 for _,e in pairs(s.find_entities_filtered{type='inserter'}) do local f=e.get_filter(1) if f and f.name:find('magazine') then e.set_filter(1,'piercing-rounds-magazine') e.set_filter(2,'firearm-magazine') n=n+1 end end P(n)")
def silo_lds(rounds=14):
    """the spider's robots put its low density structures into the silo, a stack at a time, while parts are made"""
    for k in range(rounds):
        if trunk().get("low-density-structure", 0) < 10: break
        bring(-112, 172, {"low-density-structure": (1, 50), "processing-unit": (0, 50)}); run(900)
    q = silo(); print("  silo parts", q["parts"], q["inp"], trunk().get("low-density-structure", 0)); return q["parts"]
def keel_makes(recipe_):
    """the science machine of Keel makes something else for a while: magazines out of plates weigh a third of what they would on a rocket"""
    return lua(PL + f"local e=s.find_entities_filtered{{name='assembling-machine-2'}}[1] for n,c in pairs(e.set_recipe('{recipe_}') or {{}}) do if type(c)=='table' then pl.hub.insert{{name=c.name,count=c.count}} end end P(e.get_recipe().name)")
def fly(to, stay=30):
    """the platform's round: the stop named, for so many seconds"""
    return lua(PL + f"pl.schedule={{current=1,records={{{{station='{to}',wait_conditions={{{{type='time',compare_type='or',ticks={stay*60}}}}}}}}}}} pl.paused=false P(pl.state)")
def flight():
    return jl(PL + "local T=s.find_entities_filtered{name='thruster'}[1] local f=T and T.get_fluid_contents() or {} local g={} for _,e in pairs(s.find_entities_filtered{name='gun-turret'}) do g[#g+1]=e.get_item_count() end R={state=pl.state,speed=pl.speed,dist=pl.distance or -1,at=pl.space_location and pl.space_location.name,fluid=f,thr=T and T.status,ammo=g,hub=pl.hub.health,plants={}} for _,e in pairs(s.find_entities_filtered{name='chemical-plant'}) do local r=e.get_recipe() R.plants[#R.plants+1]={r and r.name,e.status,serpent.line(e.get_fluid_contents())} end")
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
