"""standing.py: the model of all that stands so far, kept between runs of the scripts (out/.stand.pickle), for building it anew takes fifteen seconds. Made again whenever any script before relief2.py changes."""
import hashlib, pickle, glob, os
CHAIN = "led base growth ring steel works east oilworks blue guard labs north metal defence arms packs trail far north_cu steelb relief tune coalpower floors faroil requesters relief2".split()
def stand():
    key = hashlib.sha1(b"".join(open(f + ".py", "rb").read() for f in CHAIN) + b"".join(open(f, "rb").read() for f in sorted(glob.glob("out/*_raw.fkp")))).hexdigest(); f = "out/.stand.pickle"
    if os.path.exists(f):
        k, b = pickle.load(open(f, "rb"))
        if k == key: return pickle.loads(b)
    from relief2 import all_relief2
    w = all_relief2(); w.finish() if 0 else None; b = pickle.dumps(w); pickle.dump((key, b), open(f, "wb")); return pickle.loads(b)
if __name__ == "__main__": stand()
