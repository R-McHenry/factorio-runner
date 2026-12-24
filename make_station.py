"""The station over Nauvis, through the toolkit's own platform compiler (spine/make_lantern.py), writing here and not there."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
sys.path[:0] = [ROOT, os.path.join(ROOT, "spine")]
import make_lantern as L
L.HERE, L.OUT, L.HERE_E = HERE, os.path.join(HERE, "out"), None
L.ship("station", box=(-11, -9, 10, 11))
