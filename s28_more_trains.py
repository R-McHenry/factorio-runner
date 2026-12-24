"""Stage 28: engines for the robots out of the blue works, so new locomotives can be made; a second train of copper to the west."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from s27_lasers import *
def engine_tap(n=60):
    """a hand at the last engine machine gives its engines to a provider chest, up to n in the robots' stock"""
    p = Plan("engine tap"); p.ins(231, -30, N, "long-handed-inserter", **K("engine-unit", n)); p.chest(231, -32, "passive-provider-chest"); return p
def lds_pods(centres=((208, 80), (221, 80)), n=80):
    """low density structure at home, beside the copper station's store: the west has too little copper for it"""
    P_ = []
    for c in centres:
        p = fast_pod(*c, {k: ("low-density-structure", n) for k in "NESW"}, {"copper-plate": 240, "steel-plate": 40, "plastic-bar": 80}); p.name = f"lds pod {c}"
        for e in p.ents:
            if e["name"] == "assembling-machine-2": e["name"] = "assembling-machine-1"
        P_.append(p)
    return P_
def west_copper_train(c=-17):
    """a second train of the group "West plates", copper only, from the empty depot at c"""
    p = Plan("west copper train"); train(p, dict(c=c, side="s", end=98), "copper-plate", "Copper", "West metals", group="West plates"); return p
def copper_only():
    return lua("local n=0 for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='West plates' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,'copper-plate') n=n+1 end end end end P(n)")
def steel_furnaces(product="copper-plate", n=48):
    """orders the stone furnaces that smelt this up to steel furnaces: twice the plates from the same columns"""
    return lua(f"local k=0 for _,e in pairs(S.find_entities_filtered{{name='stone-furnace',force=F}}) do local r=e.get_recipe() or (e.previous_recipe and e.previous_recipe.name) if r and r.name=='{product}' and k<{n} and not e.to_be_upgraded() and e.order_upgrade{{target='steel-furnace',force=F}} then k=k+1 end end P(k)")
def eeu_branch():
    """electric engine units join the west goods belt, on the lane of the low density structures"""
    p = Plan("eeu branch"); p.ins(-100, 153, E, "fast-inserter"); p.add("transport-belt", -99, 153, N); poles(p, [(-100, 155)]); return p
def eeu_hands():
    """station hands: two of the five for low density structures take electric engines instead; the train's second wagon half and the Oil works' hands too"""
    return lua("""local n=0 for i,e in pairs(S.find_entities_filtered{type='inserter',area={{-47,76},{-43,92}}}) do local f=e.get_filter(1) if f and f.name=='low-density-structure' then n=n+1 if n%2==0 then e.set_filter(1,'electric-engine-unit') end end end P('hands',n)
      for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Plates to red-green' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=20 and 'low-density-structure' or k<=32 and 'electric-engine-unit' or 'processing-unit') end end end end
      for _,e in pairs(S.find_entities_filtered{type='inserter',position={112.5,23.5},radius=.4}) do e.set_filter(2,'electric-engine-unit') P('home hand') end""")
def modules(recipe_, mod="speed-module", box=(170, -50, 240, 0), each=2):
    """robots put modules into every machine that makes this and has a slot free"""
    return lua(f"""local n=0 for _,e in pairs(S.find_entities_filtered{{type={{'assembling-machine','furnace','chemical-plant','oil-refinery','lab','mining-drill'}},force=F,area={{{{{box[0]},{box[1]}}},{{{box[2]},{box[3]}}}}}}}) do local r=(e.type~='lab' and e.type~='mining-drill') and e.get_recipe() if '{recipe_}'==e.name or (r and r.name=='{recipe_}') then
      local v=e.get_module_inventory() local at={{}} for i=1,math.min(#v,{each}) do if not v[i].valid_for_read then at[#at+1]={{inventory=v.index,stack=i-1,count=1}} end end
      if #at>0 and #S.find_entities_filtered{{name='item-request-proxy',position=e.position,radius=1}}==0 then S.create_entity{{name='item-request-proxy',position=e.position,force=F,target=e,modules={{{{id={{name='{mod}'}},items={{in_inventory=at}}}}}}}} n=n+#at end end end P('modules asked',n)""")
def blue_copper():
    """the plates train of the blue works leaves the west to the copper trains and carries three slots of copper for one of iron"""
    print(calls("Plates to blue", [("Iron", {"iron-plate": 1500}, 30), ("Copper", {"copper-plate": 5500}, 90), ("Blue works metals", "empty", 120)], "Copper"))
    return lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Plates to blue' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=10 and 'iron-plate' or 'copper-plate') end end end end for _,e in pairs(S.find_entities_filtered{type='inserter',position={112.5,23.5},radius=.4}) do e.set_filter(3,'iron-plate') P('home hand') end")
def west_short():
    """the two copper trains of the west do not hold the copper station: one wagon full is enough"""
    return calls("West plates", [("Copper", {"copper-plate": 3900}, 60), ("West metals", "empty", 90)])
def frf_pod(n=60):
    """four more machines for flying robot frames, between the copper station's roboport and the Line"""
    p = fast_pod(214, 66, {k: ("flying-robot-frame", n) for k in "NESW"}); p.name = "frf pod"
    for e in p.ents:
        if e["name"] == "assembling-machine-2": e["name"] = "assembling-machine-1"
    return p
def fast_belts(*boxes, to="fast-transport-belt"):
    """orders the belts in these boxes up to fast ones"""
    B = ",".join("{{%d,%d},{%d,%d}}" % b for b in boxes)
    return lua(f"local k=0 for _,b in pairs{{{B}}} do for _,e in pairs(S.find_entities_filtered{{name='transport-belt',force=F,area=b}}) do if not e.to_be_upgraded() and e.order_upgrade{{target='{to}',force=F}} then k=k+1 end end end P(k)")
CU_PLATES = [(159, 125, 197, 126), (196, 76, 197, 126)]          # the copper smelter's plate belt to the station
CU_ORE = [(164, 76, 165, 124), (173, 76, 174, 98), (173, 98, 175, 124)]     # its two ore belts
HOME_L = [(32, 27), (36, 30), (40, 30), (22, 23), (26, 23), (50, 23), (30, -4), (40, -4), (50, -5), (60, -4)]
COAL_L2 = [(368, -158), (360, -160), (360, -157), (366, -166), (352, -160), (352, -157), (376, -138), (383, -138), (408, -148), (408, -152)]
IRON_L2 = [(278, -62), (278, -74), (286, -76), (290, -44), (284, -50), (120, -36), (100, -36), (84, -36)]
NORTH_L = [(200, -48), (206, -48), (232, -48), (238, -44), (188, -52), (180, -52)]
def laser_posts(pts, name="laser posts"):
    """lasers, each with its own medium pole beside it"""
    p = lasers(pts, name); poles(p, [(x+2, y+1) for x, y in pts]); return p
def west_to_blue():
    """the second copper train of the west leaves its group and brings copper to the blue works; it keeps its load and its interrupts"""
    print(lua("""local best for _,t in pairs(game.train_manager.get_trains{}) do local s=t.get_schedule() if s.group=='West plates' and (not best or t.get_item_count('copper-plate')>best.get_item_count('copper-plate')) then best=t end end best.get_schedule().group='Copper to blue' P(best.id,best.get_schedule().group,best.get_schedule().interrupt_count)"""))
    return calls("Copper to blue", [("Copper", {"copper-plate": 3900}, 60), ("Blue works metals", "empty", 90)], "Blue works metals")
def quick_hands(x0, y0, x1, y1, to="fast-inserter"):
    """plain hands in a box go up to fast ones; their filters stay"""
    return lua(f"local k=0 for _,e in pairs(S.find_entities_filtered{{name='inserter',force=F,area={{{{{x0},{y0}}},{{{x1},{y1}}}}}}}) do if e.order_upgrade{{target='{to}',force=F}} then k=k+1 end end P(k)")
def new_train(group, item, load, unload, c=-17):
    """a further train from the empty depot at c; stays by hand until all four pieces stand (else it splits)"""
    p = Plan("train "+group); train(p, dict(c=c, side="s", end=98), item, load, unload, group=group); return p
def go_group(group, item):
    """gives it the interrupts of the copper trains, sets its wagon slots, lets it go"""
    return lua(f"""local src,t for _,q in pairs(game.train_manager.get_trains{{}}) do local g=q.get_schedule().group if g=='Copper ore' then src=q elseif g=='{group}' then t=q end end if not t then P('no train') return end
      local s=t.get_schedule() if s.interrupt_count==0 then s.set_interrupts(src.get_schedule().get_interrupts()) end for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,'{item}') end end P(#t.carriages,s.interrupt_count,t.state)""")
def plastic_heavy(n=3500):
    """the oil goods train takes n plastic a trip and gives sulfur only four slots a wagon"""
    print(calls("Oil goods", [("Oil goods", {"plastic-bar": n}, 100), ("Blue works goods", "empty", 100)]))
    return lua("for _,t in pairs(game.train_manager.get_trains{}) do if t.get_schedule().group=='Oil goods' then for _,c in pairs(t.cargo_wagons) do local i=c.get_inventory(defines.inventory.cargo_wagon) for k=1,#i do i.set_filter(k,k<=36 and 'plastic-bar' or 'sulfur') end end end end P('ok')")
def steel_round():
    """steel goes to the blue works again; the west holds 11,000"""
    return calls("Steel", [("Steel", {"steel-plate": 3000}, 120), ("Blue works goods", "empty", 60), ("Oil works", "empty", 40)], "Blue works goods")
def more_steam(rows=range(8, 12), side="E"):
    """further boiler rows on the steam plant's own belt, south of the first eight; each half row is 1.8 MW"""
    from s22_steam import BX, Y0
    p = Plan("more steam")
    for r in rows:
        y = Y0+3*r
        if side == "E": p.ins(BX+1, y+1, E); p.add("boiler", BX+2, y, E); p.add("steam-engine", BX+4, y, E); p.add("steam-engine", BX+9, y, E); poles(p, [(BX+1, y+2)]); poles(p, [(BX+14, y+2)]) if r % 2 == 0 else None
        else: p.ins(BX-1, y+1, W); p.add("boiler", BX-3, y, W); p.add("steam-engine", BX-8, y, W); p.add("steam-engine", BX-13, y, W); poles(p, [(BX-1, y+2)]); poles(p, [(BX-14, y+2)]) if r % 2 == 0 else None
    return p
if __name__ == "__main__":
    for a in sys.argv[1:]: print("==", a); r = eval(a); r is not None and print(r)
