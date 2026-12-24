"""The blue works north of the stubs at c 207 (iron west belt x 202, copper east belt x 211) and c 239 (plastic|sulfur on x 234, steel on x 243)"""
from fkc import *
A = "Assembler<entity=assembling-machine-2, recipe=%s>"
L = ['import Assembler from "machines.fk"']; names = {}
def m(tag, recipe, pts):
    names[tag] = []
    for i, (x, y) in enumerate(pts):
        n = f"{tag}{i+1}"; names[tag].append(n); L.append(f"{n} = {A % recipe} @({x}, {y})")
def net(n, src, dst): L.append(f"net {n}: " + ", ".join(src) + " -> " + ", ".join(dst))
T = lambda t: [n+".take" for n in names[t]]; F = lambda t: [n+".feed" for n in names[t]]
m("ca", "copper-cable", [(206, -5), (214, -5), (222, -5)]); m("gc", "electronic-circuit", [(210, -5), (218, -5)])
m("ge", "iron-gear-wheel", [(228, -5)]); m("pi", "pipe", [(233, -5)])
m("cb", "copper-cable", [(203, -16), (234, -16)]); m("rc", "advanced-circuit", [(207+3*i, -16) for i in range(9)])
m("en", "engine-unit", [(204+3*i, -27) for i in range(10)])
m("bl", "chemical-science-pack", [(202+3*i, -38) for i in range(12)])
L += ["port iron: in iron-plate @(202, 4, s) rate=6/s", "port copper: in copper-plate @(211, 4, s) rate=6/s",
      "port plastic, sulfur: in plastic-bar | sulfur @(234, 4, s) rate=2.5/s", "port steel: in steel-plate @(243, 4, s) rate=1/s", "port blue: out chemical-science-pack @(196, -47, w)"]
net("fe", ["iron"], F("gc")+F("ge")+F("pi")); net("cu", ["copper"], F("ca")+F("cb")); net("cable1", T("ca"), F("gc")); net("cable2", T("cb"), F("rc"))
net("green", T("gc"), F("rc")); net("pla", ["plastic"], F("rc")); net("gears", T("ge"), F("en")); net("pipes", T("pi"), F("en")); net("ste", ["steel"], F("en"))
net("eng", T("en"), F("bl")); net("redc", T("rc"), F("bl")); net("sul", ["sulfur"], F("bl")); net("packs", T("bl"), ["blue"])
if __name__ == "__main__": compile_("blue", "\n".join(L)+"\n", (196, -52, 252, 4), ground=None)
