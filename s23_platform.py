"""Stage 23: space science. Pods turned to platform parts; guns round the home works; the raid lessons."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s22_steam import *
NORTH = [(96,-31),(104,-31),(112,-31),(120,-31),(128,-31),(136,-29),(144,-27),(66,-26),(74,-26),(58,-24),(50,-26)]
HOME = [(20,5),(45,6),(72,4),(45,17),(76,-6),(26,-8)]
EAST = [(304,-62),(304,-58),(304,-40),(304,-36),(304,-20),(304,-16),(284,-70),(290,-72)]
FAR = [(418,-190),(418,-186),(420,-205),(420,-209),(384,-205),(384,-190)]
def pods():
    parts_pod(30,12,{"W":("solar-panel",10),"N":("piercing-rounds-magazine",400),"E":("electronic-circuit",400)},{"iron-plate":80,"copper-cable":60,"electronic-circuit":45,"steel-plate":40,"firearm-magazine":40,"copper-plate":60,"iron-gear-wheel":10})
    parts_pod(30,21,{"N":("pipe-to-ground",60),"E":("construction-robot",60),"S":("pipe",300),"W":("explosive-rocket",400)},{"iron-plate":120,"flying-robot-frame":10,"electronic-circuit":20,"explosives":90,"rocket":60,"pipe":60,"boiler":0,"steam-engine":0,"stone-furnace":0})
    parts_pod(39,12,{"S":("crusher",2),"W":("asteroid-collector",2),"N":("cargo-landing-pad",1),"E":("explosive-rocket",400)},{"steel-plate":50,"concrete":200,"processing-unit":20,"electric-engine-unit":20,"low-density-structure":40,"explosives":60,"rocket":50})
    parts_pod(57,12,{"N":("space-platform-foundation",100),"S":("copper-cable",400),"W":("firearm-magazine",300),"E":("electronic-circuit",300)},{"steel-plate":80,"copper-cable":120,"copper-plate":100,"iron-plate":80})
    parts_pod(66,12,{"N":("rocket",300),"E":("explosive-rocket",400),"S":("chemical-plant",4)},{"explosives":90,"rocket":60,"iron-gear-wheel":10,"iron-plate":60,"steel-plate":40,"electronic-circuit":20,"pipe":20,"piercing-rounds-magazine":10})
def ac_tap(n=600):
    p = Plan("advanced circuit tap"); p.ins(202, -33, W, "fast-inserter", **{**fl("advanced-circuit"), **K("advanced-circuit", n)}); p.chest(201, -33, "passive-provider-chest"); poles(p, [(202, -34)]); return p
PL = "local pl for _,q in pairs(F.platforms) do pl=q end local s=pl.surface "
KEEL_TILES = [(-5,-7,4,-6), (5,-5,7,6), (-8,-2,-6,3), (-5,5,4,7)]          # added to the hub's own 10x10
KEEL = [  # name, top-left tile, way (0 N 4 E 8 S 12 W; hands: the raw way, that is where they take from), recipe
    ("asteroid-collector",-4,-8,0,None), ("asteroid-collector",1,-8,0,None), ("inserter",-3,-5,0,None), ("inserter",2,-5,0,None),
    ("assembling-machine-2",5,-5,0,"space-science-pack"), ("inserter",4,-4,12,None), ("inserter",4,-3,4,None),
    ("crusher",5,0,0,"carbonic-asteroid-crushing"), ("inserter",4,0,12,None), ("inserter",4,2,4,None),
    ("crusher",-7,0,0,"oxide-asteroid-crushing"), ("inserter",-5,0,4,None), ("inserter",-5,2,12,None),
    ("solar-panel",-5,5,0,None), ("solar-panel",-2,5,0,None), ("solar-panel",1,5,0,None), ("solar-panel",5,4,0,None),
    ("medium-electric-pole",-1,-5,0,None), ("medium-electric-pole",4,-1,0,None), ("medium-electric-pole",-5,1,0,None), ("medium-electric-pole",-3,4,0,None), ("medium-electric-pole",2,4,0,None)]
WH = {"asteroid-collector":(3,3),"inserter":(1,1),"fast-inserter":(1,1),"assembling-machine-2":(3,3),"crusher":(2,3),"solar-panel":(3,3),"medium-electric-pole":(1,1)}
def keel_tiles():
    """the floor, as ghosts; the hub lays what the rockets bring up"""
    return lua(PL + "local n=0 " + "".join(f"for x={a},{c} do for y={b},{d} do if s.get_tile(x,y).name~='space-platform-foundation' and #s.find_entities_filtered{{name='tile-ghost',position={{x+.5,y+.5}},radius=.4}}==0 then s.create_entity{{name='tile-ghost',inner_name='space-platform-foundation',position={{x+.5,y+.5}},force=F}} n=n+1 end end end " for a, b, c, d in KEEL_TILES) + "P(n)")
def keel_build():
    out = []
    for n, x, y, d, r in KEEL:
        w, h = WH[n]; q = f"{{{x+w/2},{y+h/2}}}"
        out.append(lua(PL + f"if #s.find_entities_filtered{{name='{n}',position={q},radius=.3}}+#s.find_entities_filtered{{ghost_name='{n}',position={q},radius=.3}}>0 then P('is') return end local g=s.create_entity{{name='entity-ghost',inner_name='{n}',position={q},direction={d},force=F" + (f",recipe='{r}'" if r else "") + "} " + (f"if g then g.set_recipe('{r}') end " if r else "") + "P(g and 'ok' or 'no')"))
    return out
def keel_rules():
    """collectors take one kind each; hands stop by the hub's count, wired red to the hub"""
    return lua(PL + """local hub=pl.hub local C=defines.wire_connector_id.circuit_red
      local function rule(x,y,name,k) local e=s.find_entities_filtered{name='inserter',position={x,y},radius=.4}[1] if not e then return end
        e.get_wire_connector(C,true).connect_to(hub.get_wire_connector(C,true)) local b=e.get_or_create_control_behavior() b.circuit_enable_disable=true
        b.circuit_condition={first_signal={type='item',name=name},comparator='<',constant=k} end
      local L=s.find_entities_filtered{name='asteroid-collector'}
      for _,e in pairs(L) do if #L==1 then e.set_filter(1,'oxide-asteroid-chunk') else e.set_filter(1,e.position.x<0 and 'carbonic-asteroid-chunk' or 'oxide-asteroid-chunk') e.set_filter(2,nil) end end
      rule(-2.5,-4.5,'carbonic-asteroid-chunk',4) rule(2.5,-4.5,'oxide-asteroid-chunk',8) rule(4.5,.5,'carbon',150) rule(-4.5,.5,'ice',300) P(#L)""")
def keel():
    return jl(PL + "local r={hub={},ghosts={},state={},tiles=s.count_tiles_filtered{name='space-platform-foundation'}} for _,c in pairs(pl.hub.get_inventory(defines.inventory.hub_main).get_contents()) do r.hub[c.name]=c.count end for _,e in pairs(s.find_entities_filtered{type={'entity-ghost','tile-ghost'}}) do r.ghosts[e.ghost_name]=(r.ghosts[e.ghost_name] or 0)+1 end for _,e in pairs(s.find_entities_filtered{force=F}) do if e.type~='entity-ghost' and e.type~='tile-ghost' then local k=e.name..':'..(e.status or '') r.state[k]=(r.state[k] or 0)+1 end end R=r")
def launch():
    """the ready rocket goes to the platform with what is in it"""
    return lua("local e=S.find_entities_filtered{name='rocket-silo'}[1] local pl for _,q in pairs(F.platforms) do pl=q end P(e.launch_rocket({type=defines.cargo_destination.station,station=pl.hub}))")
def silo():
    return jl("local e=S.find_entities_filtered{name='rocket-silo'}[1] local r={parts=e.rocket_parts,st=e.rocket_silo_status,ready=defines.rocket_silo_status.rocket_ready,cargo={},inp={}} local v=e.get_inventory(defines.inventory.rocket_silo_rocket) if v then for _,c in pairs(v.get_contents()) do r.cargo[c.name]=c.count end end for _,c in pairs(e.get_inventory(defines.inventory.crafter_input).get_contents()) do r.inp[c.name]=c.count end R=r")
def war_pods():
    parts_pod(57,12,{"N":("rocket",400),"W":("rocket",400),"E":("piercing-rounds-magazine",400),"S":("firearm-magazine",300)},{"explosives":100,"iron-plate":200,"firearm-magazine":40,"copper-plate":60,"steel-plate":40,"copper-cable":0,"electronic-circuit":0,"iron-gear-wheel":0,"iron-stick":0,"pipe":0})
    parts_pod(66,12,{"N":("rocket",300),"E":("explosive-rocket",600),"S":("fast-inserter",30)},{"explosives":150,"rocket":60,"iron-plate":80,"iron-gear-wheel":0,"steel-plate":0,"advanced-circuit":0,"iron-stick":0,"stone":0,"stone-brick":0,"electronic-circuit":10,"inserter":10})
    parts_pod(30,21,{"N":("explosive-rocket",600),"W":("explosive-rocket",600),"E":("construction-robot",60),"S":("explosive-rocket",600)},{"explosives":200,"rocket":120,"iron-plate":0,"flying-robot-frame":10,"electronic-circuit":20,"assembling-machine-1":0,"iron-gear-wheel":0,"steel-plate":0,"pipe":0,"inserter":0,"copper-plate":0,"transport-belt":0,"stone-brick":0,"advanced-circuit":0})
def plain_pods():
    """what the pods with plain chests get, asked anew"""
    feed(30,12,{"explosives":200,"iron-plate":500,"steel-plate":50,"firearm-magazine":100,"copper-plate":100,"electronic-circuit":10}); feed(39,12,{"steel-plate":20,"processing-unit":10,"electric-engine-unit":16,"low-density-structure":20,"explosives":120,"rocket":60})
def pad_asks(items):
    """what the landing pad calls down from Keel. Chunks take a hub slot each, so a surplus is called down too"""
    L = " ".join(f"c.set_slot({i+1},{{value={{type='item',name='{k}',quality='normal',comparator='='}},min={n}}})" for i, (k, n) in enumerate(items.items()))
    return lua("local e=S.find_entities_filtered{name='cargo-landing-pad'}[1] local pt for _,q in pairs(e.get_logistic_point()) do if q.mode==defines.logistic_mode.requester or q.mode==defines.logistic_mode.buffer then pt=q end end local c=pt.get_section(1) or pt.add_section() for i=c.filters_count,1,-1 do c.clear_slot(i) end " + L + " P('asks')")
def rocket_with(items):
    """the spider's robots load the ready rocket {item: count} (a slot for every stack) and it goes up"""
    L, slot = [], 0
    go((-104, 170)); T = trunk(); mods = []
    for k, n in items.items():
        n = min(n, T.get(k, 0)); z = int(lua(f"P(prototypes.item['{k}'].stack_size)")); at = []
        while n > 0: at.append(f"{{inventory=defines.inventory.rocket_silo_rocket,stack={slot},count={min(n, z)}}}"); n -= z; slot += 1
        if at: mods.append(f"{{id={{name='{k}'}},items={{in_inventory={{{','.join(at)}}}}}}}")
    lua("local e=S.find_entities_filtered{name='rocket-silo'}[1] S.create_entity{name='item-request-proxy',position=e.position,force=F,target=e,modules={" + ",".join(mods) + "}}")
    for i in range(6):
        run(600)
        if int(lua("local e=S.find_entities_filtered{name='rocket-silo'}[1] P(S.count_entities_filtered{name='item-request-proxy',position=e.position,radius=2})")) == 0: break
    q = silo(); r = launch(); print("  rocket", q["cargo"], q["parts"], r); return r
def space_labs(each=8):
    """called as time goes by: space packs to the labs"""
    return feed_labs("space-science-pack", each)
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
