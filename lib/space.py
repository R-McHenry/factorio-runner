"""The science platform over Nauvis: one collector, one crusher, one assembler 1 (Nauvis' own, retired and flown up), four of the kit's solar panels.
The crusher's recipe and the hands' filters follow the hub's contents."""
from brain import *
def paste_on(g, surface, bp, free=False):
    """a blueprint with its floor as ghosts on another surface"""
    st = bp.string()
    r = g.lua("local s=game.surfaces['"+surface+"'] local i=game.create_inventory(1) i[1].import_stack([==["+st+"]==]) "
      "local g=i[1].build_blueprint{surface=s,force=F,position={0,0},build_mode=defines.build_mode.forced,skip_fog_of_war=false} "
      + ("for k=1,9 do for _,e in pairs(s.find_entities_filtered{type={'entity-ghost','tile-ghost'}}) do if e.valid then e.silent_revive{raise_revive=true} end end end " if free else "")
      + "rcon.print(#g) i.destroy()")
    return int(r)
CHUNK = {"carbon": ("carbonic-asteroid-chunk", "carbonic-asteroid-crushing"), "ice": ("oxide-asteroid-chunk", "oxide-asteroid-crushing")}
def science(panels=4):
    b = BP()
    # the hub is not in the drawing; `join` reads its contents onto the wire and sets its request, as its window does
    cr = E(b, "crusher", -4, -7, 4, w=3, h=2, control_behavior=dict(set_recipe=True))
    i1 = E(b, "inserter", -4, -5, 8, use_filters=True, control_behavior=dict(circuit_set_filters=True)); E(b, "inserter", -2, -5, 0)
    E(b, "assembling-machine-1", 1, -8, w=3, h=3, recipe="space-science-pack"); E(b, "inserter", 1, -5, 8); E(b, "inserter", 3, -5, 0)
    co = E(b, "asteroid-collector", -8, -1, 12, w=3, h=3, control_behavior=dict(circuit_set_filters=True)); i2 = E(b, "inserter", -5, 0, 12, use_filters=True, control_behavior=dict(circuit_set_filters=True))
    # carbon first; ice when there is carbon enough
    B = Brain(b); chunk = lambda k: CHUNK[k][0]; rec = lambda k: dict(name=CHUNK[k][1], type="recipe")
    lack = lambda k: cond(k, "<", 200); has = lambda k: cond(chunk(k), ">", 0)
    d1 = B.dec(-1, -8, [lack("carbon"), has("carbon")], [out(rec("carbon"), 1), out(chunk("carbon"), 1)])
    d2 = B.dec(-7, -8, [lack("ice"), has("ice"), cond("carbon", ">=", 200), cond("ice", "<", 200, kind="or"), has("ice"), cond(chunk("carbon"), "=", 0)], [out(rec("ice"), 1), out(chunk("ice"), 1)])
    f1 = B.dec(-5, -8, [cond(chunk("carbon"), "<", 60)], [out(chunk("carbon"), 1)]); f2 = B.dec(-6, -8, [cond(chunk("ice"), "<", 60)], [out(chunk("ice"), 1)])
    pA = E(b, "medium-electric-pole", -1, -6); pC = E(b, "medium-electric-pole", 4, -2); pD = E(b, "medium-electric-pole", -5, 2); pE = E(b, "medium-electric-pole", -1, 4)
    for u, w in ((pA, pC), (pA, pD), (pD, pE)): b.wire(u, 5, w, 5)
    b.wire(d2, 1, f2, 1); b.wire(d1, 1, f1, 1); b.wire(f1, 1, f2, 1)
    b.wire(d1, 4, d2, 4); b.wire(d1, 4, cr, 2); b.wire(cr, 2, i1, 2)
    b.wire(f1, 4, f2, 4); b.wire(f2, 4, i2, 2); b.wire(i2, 2, co, 2)
    at = [(5, -4), (5, -1), (-4, 5), (-1, 5)][:panels]
    for x, y in at: E(b, "solar-panel", x, y, w=3, h=3)
    return b      # the game lays the foundation under it by itself; a drawing that holds tiles is refused
def join(g, sf, plates=400):
    """the hub's window: read contents, the plates it asks Nauvis for; the wire tool: hub to the crusher's combinators"""
    g.lua(f"""local s=game.surfaces['{sf}'] local h=s.find_entities_filtered{{name='space-platform-hub'}}[1] s.platform.paused=false h.get_or_create_control_behavior().read_contents=true
local c=s.find_entity('decider-combinator',{{-6.5,-7}}) or s.find_entities_filtered{{name='entity-ghost',position={{-6.5,-7}}}}[1] c.get_wire_connector(defines.wire_connector_id.combinator_input_red,true).connect_to(h.get_wire_connector(defines.wire_connector_id.circuit_red,true))
local p=h.get_logistic_point(defines.logistic_member_index.space_platform_hub_requester) or h.get_logistic_point()[1] local q for _,c in pairs(p.sections) do if c.is_manual then q=c end end q=q or p.add_section() q.set_slot(1,{{value={{type='item',name='iron-plate',quality='normal'}},min={plates},import_from='nauvis',minimum_delivery_count=100}})""")
def packs_down(g, n=200):
    """the landing pad's window: it asks for space packs"""
    g.lua(f"""local e=S.find_entities_filtered{{name='cargo-landing-pad'}}[1] local p=e.get_logistic_point()[1] for _,x in pairs(e.get_logistic_point()) do if x.mode==defines.logistic_mode.requester or x.mode==defines.logistic_mode.buffer then p=x end end
local q for _,c in pairs(p.sections) do if c.is_manual then q=c end end q=q or p.add_section() q.set_slot(1,{{value={{type='item',name='space-science-pack',quality='normal'}},min={n}}})""")
