"""BENCH: who should shoot at what. The same hull at 60 % of the way, full throttle."""
import sys; from works import *
V = [dict(launch=("medium",)), dict(launch=("medium",), gun=("small", "medium")), dict(launch=("medium",), corner=("big", "medium"), gun=("small", "medium")), dict(launch=("medium",), corner=("medium",), gun=("small",))]
jobs = []
for v in V: base = dict(S.AIM); S.AIM.update(v); jobs.append((float(sys.argv[1]), int(sys.argv[2]), S.ship().string())); S.AIM.clear(); S.AIM.update(base)
many(jobs, 40, 6)
