"""rocket rows: at the far end, narrower and wider, and what the launchers aim at"""
from try3 import *
k = know()
M, B, S_ = ("medium",), ("medium", "big"), ("medium", "small")
jobs = [("rig", [bow("RRG w40 d.98 t2", .98, close="RRG", thr=2), bow("RRG w40 d.98 t3 med only", .98, close="RRG", thr=3, raim=M)]),
        ("rig2", [bow("RG w24 d.5 t3", .5, w=24, close="RG", thr=3), bow("RRG w24 d.98 t2", .98, w=24, close="RRG", thr=2)]),
        ("rig3", [bow("RG w40 d.5 t3 med only", .5, close="RG", raim=M), bow("RG w40 d.5 med+small", .5, close="RG", raim=S_)])]
run(jobs, k)
