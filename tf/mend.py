import sys
from s32_robots_fuel import *
def mend(b, *pts, extra={}, stay=14, maxmin=.8):
    W=wants(b); print("wants",W)
    if not W: return
    stockup({**{k:v+3 for k,v in W.items()},**extra,"explosive-rocket":600,"repair-pack":50,"construction-robot":20},maxmin=maxmin)
    build(*pts,stay=stay); print("left",wants(b),f"{tick()/3600:.1f}",arms_left(),raiders())
