"""Step 6b: the control blocks of the one assembler and the one furnace. From here on no recipe is set by hand."""
import sys; sys.path.insert(0, 'challenge/lib')
from brain import *
AM1 = ["iron-gear-wheel", "copper-cable", "electronic-circuit", "iron-stick", "pipe", "decider-combinator", "arithmetic-combinator", "constant-combinator", "medium-electric-pole",
       "transport-belt", "inserter", "electric-mining-drill", "assembling-machine-2", "engine-unit", "pump", "pumpjack", "oil-refinery", "chemical-plant", "steel-furnace", "pipe-to-ground", "automation-science-pack", "logistic-science-pack"]
T1 = {"iron-gear-wheel": 40, "copper-cable": 120, "electronic-circuit": 40, "iron-stick": 10, "pipe": 20, "transport-belt": 30, "inserter": 15, "decider-combinator": 6, "constant-combinator": 2, "arithmetic-combinator": 2, "logistic-science-pack": 30, "automation-science-pack": 30}
SMELT = ["copper-plate", "iron-plate", "stone-brick", "steel-plate"]
TS = {"copper-plate": 150, "iron-plate": 200, "stone-brick": 0, "steel-plate": 0}
def build():
    b = BP(); B = Brain(b)
    B.crafter(5, AM1, .5, T1, "assembling-machine-1"); f = B.furnace(20, SMELT, 1, TS, "stone-furnace")
    # the stock: roboport -> its pole -> the machines' poles -> the blocks' first poles
    rp = E(b, "roboport", 6, 6, w=4, h=4, control_behavior=dict(read_items_mode=1)); P = {p: E(b, "medium-electric-pole", *p) for p in [(8, 11), (0, 12), (-9, 12), (-9, 17), (-9, 7)]}
    for a, c in [((8, 11), (0, 12)), ((0, 12), (-9, 12)), ((-9, 12), (-9, 17)), ((-9, 12), (-9, 7))]: b.wire(P[a], 1, P[c], 1); b.wire(P[a], 5, P[c], 5)
    b.wire(rp, 1, P[(8, 11)], 1); b.wire(P[(-9, 17)], 1, B.rows[20]["pole"], 1); b.wire(P[(-9, 7)], 1, B.rows[5]["pole"], 1); b.wire(P[(-9, 7)], 5, B.rows[5]["pole"], 5)
    return b
def look(g):
    return g.lua("""for _,p in pairs{{-9.5,5.5},{-10,20}} do local e=S.find_entities_filtered{position=p,type={'assembling-machine','furnace'}}[1] if e then local st for k,v in pairs(defines.entity_status) do if v==e.status then st=k end end rcon.print(e.name..' '..tostring(e.get_recipe() and e.get_recipe().name)..' '..st) end end
for _,p in pairs{{-12.5,5.5},{-12.5,20.5}} do local r=S.find_entities_filtered{name='requester-chest',position=p}[1] if r then local s='chest '..serpent.line(r.get_inventory(1).get_contents()):gsub('quality = "normal"','') ..' REQ ' for _,f in pairs(r.get_logistic_point(defines.logistic_member_index.logistic_container).filters or {}) do s=s..f.name..'='..f.count..' ' end rcon.print(s) end end""")
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); h = Hand(g); learn(g); b = build(); n = {}
    for e in b.ents: n[e["name"]] = n.get(e["name"], 0)+1
    for part in ("constant-combinator", "arithmetic-combinator", "decider-combinator"):
        miss = n[part]-h.stock(part)[0]-int(g.lua(f"rcon.print(S.count_entities_filtered{{name='{part}'}})"))
        while miss > 0: k = min(miss, 12); h.craft(part, k); miss -= k
    h.request(REQ_X, 5, {}); h.request(REQ_X, 20, {"coal": 5})
    g.paste(b); built(g, what="control block")
    for x in (INS_X, OUT_X): upgrade(g, x, 5, "inserter", "fast-inserter")
    built(g, 120, "fast hands"); g.save("s06b")
    h.research("automation-2", "logistics", "advanced-material-processing", "engine", "fluid-handling", "oil-gathering", "research-speed-1")
