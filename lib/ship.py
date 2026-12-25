"""The ship: one thruster, one chemical plant, one crusher, one collector, one gun, one tank (water). Both machines are switched by circuit.
Plant: a recipe with one product offers it at both of its output ports, so each port has filter pumps of its own and no pipe is shared by what may stand still:
what cannot leave stays in the plant's box and is voided by the next recipe."""
from space import *
CHUNKS = {"iron-ore": ("metallic-asteroid-chunk", "metallic-asteroid-crushing"), "carbon": CHUNK["carbon"], "ice": CHUNK["ice"]}
def fluids_probe():
    """bench: a plant alone with its ports, to see where one product comes out"""
    b = BP(); E(b, "chemical-plant", 0, 0, w=3, h=3, recipe="thruster-fuel"); return b
