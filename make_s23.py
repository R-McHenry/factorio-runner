"""s23: two barrels of lubricant for the foundry maker on Vulcanus: the electric engines' assembler fills them, then goes back to engines."""
from lib import *
if __name__ == "__main__":
    a = Lay("_s23_barrel"); a.add(A2, -48, -130, "W", recipe="lubricant-barrel"); a.add(REQ, -48, -127, **reqs(barrel=4)); a.ins(-49, -128, "N", **limit("lubricant-barrel", 4)); a.ins(-48, -128, "S"); a.add(PASS, -49, -127, bar=9); a.write()
    b = Lay("_s23_back"); b.add(A2, -48, -130, "W", recipe="electric-engine-unit"); b.add(REQ, -48, -127, **reqs(engine_unit=10, electronic_circuit=20)); b.ins(-49, -128, "N", **limit("electric-engine-unit", 300)); b.ins(-48, -128, "S"); b.write()
