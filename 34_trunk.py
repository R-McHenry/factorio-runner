"""Second game, step 34 (57h): all fifty logistic robots were busy all the time, a third of them with ore, and half of the rest with flights to the electric furnace in the east, 45 tiles off.
Belts are free: both ores go up one belt (iron on its east lane, copper on its west lane) past the three furnaces, each with a long hand of its own; the electric furnace comes to row 30 of the column."""
import sys; sys.path.insert(0, 'challenge/lib'); sys.path.insert(0, 'challenge')
import importlib; from brain import *
Brain.TRUNK = True
s14 = importlib.import_module("14_efurnace"); s9 = s14.s9; s11 = s14.s11
def trunk():
    b = BP(); belt(b, [(-14, 38), (-13, 38), (-13, 36), (-14, 36)][:3]); E(b, "transport-belt", -13, 36, 12) if 0 else None
    b.ents = [e for e in b.ents if e["position"] != dict(x=-12.5, y=36.5)]; E(b, "transport-belt", -13, 36, 12)
    belt(b, [(-14, 37), (-14, 18)]); belt(b, [(-25, 30), (-25, 34), (-15, 34)])
    own = lambda n: dict(use_filters=True, filters=[dict(index=1, name=n, quality="normal", comparator="=")])
    E(b, "inserter", -14, 17, 8, **own("iron-ore"), **capped("iron-ore", 200)); E(b, "passive-provider-chest", -14, 16); E(b, "inserter", -13, 18, 12, **own("copper-ore"), **capped("copper-ore", 200)); E(b, "storage-chest", -12, 18)      # its filter: copper ore, set by `endchest`; assembler 3 needed the provider chest
    c = [(-12, 35), (-20, 35), (-28, 31)]; poles(b, c, links=list(zip(c, c[1:]))); return b
def endchest(g): return g.lua("local e=S.find_entity('storage-chest',{-11.5,18.5}) if e then e.storage_filter={name='copper-ore',quality='normal'} end rcon.print(tostring(e))")      # the furnaces choose copper only while the network holds copper ore: this chest is what tells it
def out(g, *what): g.lua("for _,z in pairs{"+",".join(what)+"} do for _,e in pairs(S.find_entities_filtered{area=z,force=F}) do if e.type~='electric-pole' or e.position.x>18 or e.position.x<-18 then e.order_deconstruction(F) end end end")
def hand20(g):
    """the wire tool: the stone furnace's hand is a fast one, the drawing's plain hand does not land on it, nor do its wires"""
    return g.lua("""local at=function(x,y) for _,e in pairs(S.find_entities_filtered{position={x,y},force=F}) do if e.type~='entity-ghost' then return e end end end local W=defines.wire_connector_id
local i,l,q,p=at(-11.5,20.5),at(-11.5,19.5),at(-12.5,20.5),at(-12.5,23) local r=i.get_wire_connector(W.circuit_red,true) r.disconnect_from(q.get_wire_connector(W.circuit_red,true)) r.connect_to(l.get_wire_connector(W.circuit_red,true)) r.connect_to(p.get_wire_connector(W.combinator_input_red,true))
l.get_or_create_control_behavior().circuit_set_filters=true l.use_filters=true rcon.print(i.name..' '..l.name..' '..p.name)""")
if __name__ == "__main__":
    g = Game(sys.argv[1]); h = Hand(g); learn(g); b = s9.whole(); n = s9.s7.count(b); print(n)
    if len(sys.argv) < 3:
      targets(g, 5, transport_belt=70, decider_combinator=8, constant_combinator=5, arithmetic_combinator=5); print(bring(g, {"transport-belt": 60, "constant-combinator": 4, "arithmetic-combinator": 4, "decider-combinator": 3}, 10800), g.clock(), flush=True)
      # the furnace in the east, its block and the ends of the two ore lines come up
      out(g, "{{12.9,-5.1},{33,1.2}}", "{{-24.9,30.1},{-15.1,31.9}}", "{{-14.9,31.1},{-13.1,38.9}}"); g.until("S.count_entities_filtered{to_be_deconstructed=true}==0", 900, 5, "old lines up"); g.run(30)
    g.paste(trunk()); relay(g, b, r5={"transport-belt": 30, "decider-combinator": 2, "constant-combinator": 1, "arithmetic-combinator": 1}); g.paste(b.part(lambda x, y, name: x < 0 and y > 17)); built(g, 1800, "trunk"); print(hand20(g), endchest(g))
    targets(g, 5, transport_belt=30, decider_combinator=2, constant_combinator=1, arithmetic_combinator=1); g.run(30)
    print("modules", bring(g, {"speed-module": 2}, 3600)); s11.modules(g, "electric-furnace", -9.5, 30.5, {"speed-module": [0, 1]}, 4); g.run(60); print(h.status()[:900]); g.save("s34")
