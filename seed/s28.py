"""Line -12's plates back to the circuit row."""
from cluster import *; from g import *
g=main(); print(decon(g,-2,-12,0,-12)); run(g,.6); L=Layout(); L.path([(-2,-12),(-2,-13)]); print(L.paste(g)); run(g,1); print(ghosts(g))
