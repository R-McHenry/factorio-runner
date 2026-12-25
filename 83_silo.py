"""Step 83 (260h): the orders for a rocket silo on Vulcanus and its first rocket, and an out-chest for the brick furnace that the robots can reach. 83_silo.py GAME [chest] [order]"""
import sys, importlib; sys.path[:0] = ["challenge/lib", "challenge"]
D = importlib.import_module("82_doors"); O, M = D.O, D.M; from vulcan import *; V, SP, L, S9, P7 = O.V, O.SP, O.L, O.S9, O.P7
if __name__ == "__main__":
    g = Game(sys.argv[1]); know(g); g.studies = False
    if "order" in sys.argv:
        vset(g, 5, concrete=1000, processing_unit=250, electric_engine_unit=200, low_density_structure=50, rocket_fuel=50, chemical_science_pack=0, logistic_science_pack=0, automation_science_pack=0, advanced_circuit=60, electronic_circuit=200, engine_unit=40)
        vset(g, 0, plastic_bar=300, sulfur=0, solid_fuel=500, lubricant=3000); vset(g, 15, steel_plate=1100, pipe=100, copper_plate=600, iron_plate=300, copper_cable=800, iron_gear_wheel=60, molten_iron=12000, molten_copper=12000)
    if "chest" in sys.argv:
        M.fit(g, "electronic-circuit", 8); M.fit(g, "advanced-circuit", 1); M.fit(g, "storage-chest", 1); M.hand(g, M.A_, None, M.AC); x, y = 14.5+SITE[0], 13.5+SITE[1]; print(D.aboard(g, storage_chest=1)); g.lua(f"local e={V}.find_entity('steel-chest',{{{x},{y}}}) if e then e.order_deconstruction(F) end"); print(g.until(f"{V}.find_entity('steel-chest',{{{x},{y}}})==nil", 200, 5, "up")); b = BP(); E(b, "storage-chest", 14, 13); paste_on(g, "vulcanus", at(b)); print(L.ghosts(g, 60)); P7.ask(g, trash="yes")
        g.lua(f"local c={V}.find_entity('requester-chest',{{14.5,-18.5}}) local p=c.get_logistic_point(defines.logistic_member_index.logistic_container) for _,q in pairs(p.sections) do if q.is_manual then for i=1,q.filters_count do local f=q.get_slot(i) if f.value and f.value.name=='stone' then q.set_slot(i,{{value=f.value,min=200}}) end end end end")
    print(S9.net(g, "iron-ore", "stone-brick", "stone", "coal", "concrete"), g.lua(f"local r=prototypes.recipe['storage-chest'] local o='' for _,i in pairs(r.ingredients) do o=o..i.name..i.amount..' ' end rcon.print(o)"))
