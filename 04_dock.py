"""Step 4: a chest and a hand load the parked spidertron (carry is refused for it); it walks out and its robots finish the iron line."""
import sys; sys.path.insert(0, 'challenge/lib')
from base import *
def dock():
    b = BP(); E(b, "requester-chest", 14, 7, **req({"electric-mining-drill": 1, "transport-belt": 12, "medium-electric-pole": 2})); E(b, "inserter", 14, 6, 8)
    p = poles(b, [(8, 11), (12, 7)], links=[((8, 11), (12, 7))]); return b
def walk(g, x, y): g.lua(f"local s=S.find_entities_filtered{{name='spidertron'}}[1] s.autopilot_destination={{{x},{y}}}")
if __name__ == "__main__":
    g = Game(sys.argv[1] if len(sys.argv) > 1 else "main"); g.paste(dock()); walk(g, 14.5, 4.5)
