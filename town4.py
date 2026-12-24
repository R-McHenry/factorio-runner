"""Town, phase 4, the northern district: one branch, two Loads. Coal from the four-million field, and steel made where its ore lies:
each drill's ore goes through two electric furnaces hand to hand, plate and then steel, and only steel takes the train."""
from town3 import *
def hop(S, no, *pts, reach=4):
    """A belt through corner tiles that dives under whatever stands in its way (tracks, belts, cliffs): at most four tiles at a time."""
    for n, ((x0, y0), (x1, y1)) in enumerate(zip(pts, pts[1:])):
        dx = (x1 > x0) - (x1 < x0); dy = (y1 > y0) - (y1 < y0); d = {(0, -1): 0, (1, 0): 4, (0, 1): 8, (-1, 0): 12}[dx, dy]; L = abs(x1 - x0) + abs(y1 - y0); at = lambda i: (x0 + dx * i, y0 + dy * i); i = 0
        while i <= L:
            if i == L and n < len(pts) - 2: break                                  # the corner belongs to the next leg
            if i < L and at(i + 1) in no:
                j = next((j for j in range(i + 2, i + reach + 2) if at(j) not in no), None)
                if j is None or j > L: raise SystemExit(f"belt cannot pass at {at(i + 1)}")
                S._one("underground-belt", *at(i), d); k = next(k for k in S.e if k[0] == "underground-belt" and k[1:3] == (at(i)[0] + .5, at(i)[1] + .5)); S.e[k]["type"] = "input"
                S.tile("underground-belt", *at(j), d, type="output"); i = j + 1; continue
            S._one("transport-belt", *at(i), d); i += 1
def steel_rows(S, x0, y0, cols):
    """Ore on belt row y0, running west. On either side pairs of electric furnaces, 3 tiles a pair; steel leaves on the outer rows y0-10 and y0+10."""
    x1 = x0 + 3 * cols - 1; ps = {}
    S.belt((x1, y0), (x0, y0))
    for side in (-1, 1):
        for c in range(cols):
            x = x0 + 3 * c; dr = 8 if side < 0 else 0                              # a hand is named by where it picks
            S.tile("fast-inserter", x + 1, y0 + side, dr); S.tile("electric-furnace", x, y0 + (side * 2 if side > 0 else -4)); S.tile("fast-inserter", x + 1, y0 + side * 5, dr)
            S.tile("electric-furnace", x, y0 + (6 if side > 0 else -8)); S.tile("inserter", x + 1, y0 + side * 9, dr)
        S.belt((x1, y0 + side * 10), (x0 - 1, y0 + side * 10))
        for k in (1, 5, 9): ps[side, k] = S.chain(MP, [(x0 + 6 * i + 2, y0 + side * k) for i in range((cols + 1) // 2)])
        S.wire(ps[side, 1][0], ps[side, 5][0]); S.wire(ps[side, 5][0], ps[side, 9][0])
    S.wire(ps[-1, 1][0], ps[1, 1][0]); return ps
def district(r=None, cliffs=()):
    S = Sheet2(); s, N = net3.north(); S.merge(s); T = town2_now(); rails = {c for k in S.e for c in tiles(*k)} | {c for k in T.e for c in tiles(*k)} | set(cliffs)
    station(S, N["steel"][0], "steel-plate", "load", belt_dir=0); station(S, N["coal"][0], "coal", "load", belt_dir=0)
    no = {c for k in S.e for c in tiles(*k)} | rails
    # steel
    mine(S, 520, -75, 4); S.belt((547, -75), (514, -75)); steel_rows(S, 496, -75, 6); S.belt((495, -85), (494, -85), (494, -66)); S._one("transport-belt", 494, -65, 12); S._one("transport-belt", 495, -65, 12)
    sx, sy = int(N["steel"][0][0]) + 4, int(N["steel"][0][1]) + 20
    hop(S, no, (493, -65), (493, -62), (461, -62), (461, sy), (sx, sy)); S._one("transport-belt", sx, sy, 0); N["steel_in"] = (sx, sy)
    # coal; the belt between the drills was missing from this drawing until 43:05: ten hours of a Load without coal, and nobody asked
    mine(S, 378, -147, 4); S.belt((378, -147), (404, -147)); cx, cy = int(N["coal"][0][0]) - 5, int(N["coal"][0][1]) - 26
    hop(S, no, (405, -147), (425, -147), (425, -100), (434, -100), (434, -78), (428, -78), (428, -36), (cx, -36), (cx, cy + 5)); N["coal_in"] = (cx, cy + 5)
    # power
    big(S, [(424, 47), (450, 53), (462, 53), (475, 31)]); big(S, [(424, 47), (427, 18), (430, -10), (430, -33), (425, -58), (436, -76), (437, -102), (423, -106), (423, -134), (408, -143)]); tie(S, (408, -143), (405.5, -147.5)); tie(S, (430, -10), (436.5, -6.5))
    big(S, [(475, 3), (459, 12)]); tie(S, (459, 12), (453.5, 8.5)); big(S, [(475, -85), (494, -90)]); tie(S, (494, -90), (498.5, -83.5)); tie(S, (510.5, -75.5), (519.5, -75.5)); return S, N
if __name__ == "__main__":
    S, N = district(); print({k: v for k, v in N.items() if k != "J"}); print("clash", clashes(S)); T = town2_now(); t = {c for k in T.e for c in tiles(*k) if k not in S.e}; print("with 2", clashes(S, t)[:8]); print(S.bill())
    for n in ("steel", "coal"):
        x, y, h = N[n][0]; print(n, sorted((k[1:4]) for k in S.e if k[0] == "transport-belt" and abs(k[1] - x) < 9 and abs(k[2] - y) < 30)[:14])
    print([k for k in T.e if k[0] == BIG and k[1] > 420 and k[2] < 60])
