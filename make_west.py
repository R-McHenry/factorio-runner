"""The west works, south of the stubs at c -81 (crude by pump on the east side, steel and coal on belt x -86) and c -113 (iron x -118, copper x -109):
advanced oil by the lake, and the four rocket goods: processing units, low density structure, rocket fuel, electric engines."""
from fkc import *
A = "Assembler<entity=assembling-machine-2, recipe=%s>"; C = "ChemPlant<recipe=%s>"; F2 = "FluidAsm<recipe=%s>"
L = ['import Assembler, ChemPlant, Refinery, Chest from "machines.fk"', 'import OffshorePump, Pump, Tank from "power.fk"',
     """module FluidAsm<entity = assembling-machine-2, recipe> box (-1, -1) (1, 1) {
  m = Literal<file="ents/crafter.ent", entity=$entity, recipe=$recipe> @(0, 0)
  port feed: in @cells box (-1, -1) (1, 1)
  port take: out @cells box (-1, -1) (1, 1)
  port in1: in @m.fluid1
}"""]; names = {}
def m(tag, piece, pts, rot=0):
    names[tag] = []
    for i, (x, y) in enumerate(pts):
        n = f"{tag}{i+1}"; names[tag].append(n); L.append(f"{n} = {piece} @({x}, {y}{', rot %d' % rot if rot else ''})")
def net(n, src, dst): L.append(f"net {n}: " + ", ".join(src) + " -> " + ", ".join(dst))
def P(t, port): return [f"{n}.{port}" for n in names[t]]
T = lambda t: P(t, "take"); F = lambda t: P(t, "feed")
m("pu", "Pump<fluid=crude-oil>", [(-80, 86), (-80, 80)], 1); m("tc", "Tank<fluid=crude-oil>", [(-73, 92)])
m("r", "Refinery<recipe=advanced-oil-processing>", [(-74, 110), (-66, 110), (-58, 110)], 2)
m("hc", C % "heavy-oil-cracking", [(-80, 124)]); m("lc", C % "light-oil-cracking", [(-74, 124)]); m("lu", C % "lubricant", [(-68, 124)]); m("so", C % "sulfur", [(-62, 124)])
m("sg", C % "solid-fuel-from-petroleum-gas", [(-56, 124)]); m("sl", C % "solid-fuel-from-light-oil", [(-50, 124)])
m("th", "Tank<fluid=heavy-oil>", [(-84, 117)]); m("tl", "Tank<fluid=light-oil>", [(-50, 115)]); m("tg", "Tank<fluid=petroleum-gas>", [(-45, 115)])
m("cp", F2 % "processing-unit", [(-108, 138), (-103, 138)]); m("ee", F2 % "electric-engine-unit", [(-97, 138), (-92, 138)])
m("ac", C % "sulfuric-acid", [(-85, 138)]); m("pl", C % "plastic-bar", [(-79, 138)]); m("rf", F2 % "rocket-fuel", [(-72, 138), (-67, 138), (-62, 138)])
m("ca", A % "copper-cable", [(-132, 111), (-124, 111), (-116, 111), (-108, 111)]); m("gc", A % "electronic-circuit", [(-128, 111), (-120, 111), (-112, 111)])
m("cb", A % "copper-cable", [(-130, 124)]); m("rc", A % "advanced-circuit", [(-126, 124), (-123, 124), (-120, 124)])
m("ge", A % "iron-gear-wheel", [(-114, 124)]); m("pi", A % "pipe", [(-109, 124)]); m("en", A % "engine-unit", [(-103, 124), (-99, 124)])
m("ld", A % "low-density-structure", [(-128, 138), (-124, 138), (-120, 138)])
for n, y in (("b_pu", 158), ("b_ld", 160), ("b_rf", 162), ("b_ee", 164)): m(n, "Chest<entity=passive-provider-chest>", [(-110, y)])
L += ["port iron: in iron-plate @(-118, 100, n) rate=6/s", "port copper: in copper-plate @(-109, 100, n) rate=11/s", "port coal, steel: in coal | steel-plate @(-86, 101, n)"]
SEA = None
def build():
    net("crude", P("pu", "front"), P("tc", "fill")+P("r", "in2")); net("water", ["sea.out"], P("r", "in1")+P("hc", "in1")+P("lc", "in1")+P("so", "in1")+P("ac", "in1"))
    net("heavy", P("r", "out1"), P("hc", "in2")+P("lu", "in1")+P("th", "fill")); net("light", P("r", "out2")+P("hc", "out1"), P("lc", "in2")+P("sl", "in1")+P("rf", "in1")+P("tl", "fill"))
    net("gas", P("r", "out3")+P("lc", "out1"), P("so", "in2")+P("sg", "in1")+P("pl", "in1")+P("tg", "fill"))
    net("lube", P("lu", "out1"), P("ee", "in1")); net("acid", P("ac", "out1"), P("cp", "in1"))
    net("solid", T("sg")+T("sl"), F("rf")); net("coals", ["coal"], F("pl")); net("steels", ["steel"], F("ld")+F("en")); net("sul", T("so"), F("ac"))
    net("fe", ["iron"], F("gc")+F("ge")+F("pi")+F("ac")); net("cu", ["copper"], F("ca")+F("cb")+F("ld"))
    net("cable1", T("ca"), F("gc")); net("cable2", T("cb"), F("rc")); net("green", T("gc"), F("rc")+F("cp")+F("ee")); net("red", T("rc"), F("cp"))
    net("plas", T("pl"), F("rc")+F("ld")); net("gears", T("ge"), F("en")); net("pipes", T("pi"), F("en")); net("engs", T("en"), F("ee"))
    for a, b in (("cp", "b_pu"), ("ld", "b_ld"), ("rf", "b_rf"), ("ee", "b_ee")): net("o_"+a, T(a), P(b, "fill"))
if __name__ == "__main__":
    os.chdir(CH); g = read_terrain("out/groundW.txt")
    pl = [q for q in pump_places(g) if -100 < q[0][0] < -60 and q[0][1] < 160]; (sx, sy), sd = min(pl, key=lambda q: q[0][1]+abs(q[0][0]+84)*.1); print("pump", sx, sy, sd)
    L.append(f"sea = OffshorePump @({sx}, {sy}, rot {sd//4})"); build()
    keep = rect(-116, 60, -110, 99) | rect(-84, 60, -81, 99) | rect(-85, 60, -84, 99) | rect(-122, 60, -105, 98) | rect(-90, 60, -85, 98)
    compile_("west", "\n".join(L)+"\n", (-136, 78, -38, 168), ground="out/groundW.txt", keep=keep)
