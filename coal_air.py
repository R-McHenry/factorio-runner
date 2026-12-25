"""The coal bay of the first line's smelter, by air: forty-eight furnaces stood without fuel from the day the coal trains stopped."""
from bay_air import *
if __name__ == "__main__":
    r = Run(log=False); f = "/home/runner/factorio-toolkit/challenge/coal_air.json"
    if sys.argv[1] == "lay": P = bay(r, 110, 35, 116, 36, "coal", n=4); P += bay(r, 120, 35, 121, 36, "coal", n=1); json.dump(P, open(f, "w")); import time; time.sleep(20)
    r.say("coal bays that ask", ask(r, json.load(open(f)), "coal", 200))
