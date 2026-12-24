"""sulfur2.py: sulfur from the eastern works' spare gas into the store (the acid plant's chest asks for it there), and a hand that lets it onto ring 2's sulfur line."""
from east_guard import *
def sulfur2(w):
    N = "power"
    with w.stage("sulfur2"):
        out = pipeway(w, (127, 19), (134, 29), "E", "E", box=(124, 12, 136, 36)); w.put("pipe", 134, 29); w.put("pipe", 135, 29); print("water", [(e.x, e.y, e.d) for e in out])
        for y in (26, 27): w.put("pipe", 135, y)
        g = dict(on=("petroleum-gas", ">", 2500), logi=("sulfur", "<", 600))
        p = w.put("chemical-plant", 137, 28, "W", recipe="sulfur", **g); h = w.put("inserter", 139, 28, "W", **g); w.put("passive-provider-chest", 140, 28)
        w.link(w.at[137, 20], p, "red"); w.link(p, h, "red"); w.pole(139, 26, N); w.put("roboport", 144, 30)
    with w.stage("sulfur2b"):
        for y in (0, 3): w.put("requester-chest", 95, y, request_filters=request(sulfur=100)); w.put("inserter", 94, y, "E", logi=("sulfur", ">", 100))
    w.autopoles("sulfur2b", "main", [e for e in w.ents.values() if e.stage == "sulfur2b"], start=[p for v in w.nets.values() for p in v if 84 <= p.x <= 104 and -20 <= p.y <= 20 and p.name.startswith("medium") and p.net != N])
    return w
if __name__ == "__main__":
    w = sulfur2(eastguard(morecoal(solid(shops(plastic4(stand())))))); w.write(only=["sulfur2", "sulfur2b"]); print(w.bill("sulfur2"), w.bill("sulfur2b"))
