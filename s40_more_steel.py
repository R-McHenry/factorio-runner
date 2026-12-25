"""Stage 40: steel holds back purple science (a pack eats 8 steel in rails and furnaces). The steel works used one side of its platform only; now the other side has
24 furnaces too, and its iron train waits for a real load."""
from s39_goods_stop import *
from line import smelter
ST_IN = dict(c=233, side="s", end=98)
def steel_two(furnace="steel-furnace"):
    p = Plan("steel two"); unload(p, ST_IN, False, item="iron-plate", coal=True, hand="inserter", chest="iron-chest")
    smelter(p, ST_IN, ("e",), furnace=furnace); p.belt([(243, 100), (243, 124)])
    return p
def iron_for_steel(): return calls("Iron to steel", [("Iron", {"iron-plate": 6000}, 90), ("Steel works", "empty", 45)])
def steel_out(): return calls("Steel", [("Steel", {"steel-plate": 1500}, 90), ("Home goods", "empty", 40), ("Blue works goods", "empty", 30)])
def mend_trains():
    """a train that lost a carriage gets it back: one ghost seven tiles beyond the end that lost it"""
    T = jl("R={} for _,t in pairs(game.train_manager.get_trains{surface=S}) do if #t.carriages==3 then local r={t.group or '',{}} for _,c in pairs(t.carriages) do r[2][#r[2]+1]={c.name,c.position.x,c.position.y,c.orientation} end R[#R+1]=r end end")
    out = []
    for g, C in T:
        a, b = (C[0], C[1]), (C[-1], C[-2])
        end, nxt = a if a[0][0] == "cargo-wagon" or a[0][0] == "fluid-wagon" else b      # the end without an engine
        dx, dy = end[1]-nxt[1], end[2]-nxt[2]
        if abs(dx) > .6 and abs(dy) > .6: out.append((g, "on a bend")); continue
        x, y = round(end[1]+dx), end[2]+dy; o = (0 if dy < 0 else .5) if abs(dx) < .6 else (.25 if dx > 0 else .75)
        p = Plan("carriage"); p.raw("locomotive", x, y, 0, orientation=o); p.place(); out.append((g, x, y))
        stockup({"locomotive": 1, "rocket-fuel": 12, "explosive-rocket": 600, "repair-pack": 50, "construction-robot": 20}, maxmin=.6); build((x+4, y), stay=6)
    lua("for _,t in pairs(game.train_manager.get_trains{surface=S}) do if t.manual_mode and #t.carriages==4 then t.manual_mode=false end end P(1)")
    return out
def coal_room():
    """every chest that holds coal at the smelters, steel and oil works takes a full load, and the hands that take coal out of wagons there are fast"""
    return lua("""local n,m=0,0 for _,st in pairs(game.train_manager.get_train_stops{surface=S}) do local b=st.backer_name if b=='Steel works' or b:find('smelter') then
      for _,e in pairs(S.find_entities_filtered{type='container',area={{st.position.x-10,st.position.y-26},{st.position.x+8,st.position.y}}}) do if e.get_inventory(1).get_item_count('coal')>0 then e.get_inventory(1).set_bar() n=n+1 end end
      for _,e in pairs(S.find_entities_filtered{name='inserter',area={{st.position.x-10,st.position.y-26},{st.position.x+8,st.position.y}}}) do local f=e.get_filter(1) if f and (f.name.name or f.name)=='coal' then e.order_upgrade{target='fast-inserter',force=F} m=m+1 end end end end P(n,m)""")
def coal_two(): return calls("Coal 2", [("Coal mine", {"coal": 3000}, 120), ("Steel works", "empty", 80), ("Oil works", "empty", 60)], "Steel works")
