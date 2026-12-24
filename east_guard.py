"""east_guard.py: eight clumps between the coal station, the eastern oil works and the nests that came to stand at 192,0: written after a pack took a refinery and the spidertron there (32 h)."""
from solid import *
from defence import guard2
LINE = [(148, -34), (150, -18), (152, -2), (152, 14), (152, 30), (142, 44), (162, 48), (134, 66)]
def eastguard(w): g = guard2(w, "east_guard", LINE); print(len(g), "turrets", g[::4]); return w
if __name__ == "__main__":
    w = eastguard(morecoal(solid(shops(plastic4(stand()))))); w.write(only=["east_guard"])
