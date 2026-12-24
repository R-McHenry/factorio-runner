"""more engines on the same bow, with late research (explosives 13, bullets 13, railgun speed 8)"""
from try3 import *
k = know(8, 1, 13, 13, 13); S_ = ("medium", "small", "big")
jobs = [("rig", [bow("RRG d.98 t4", .98, close="RRG", thr=4), bow("RRG d.98 t6", .98, close="RRG", thr=6)]),
        ("rig2", [bow("RG d.98 t4", .98, close="RG", thr=4, raim=S_), bow("RG d.98 t2", .98, close="RG", thr=2, raim=S_)]),
        ("rig3", [bow("RG d.5 t6", .5, close="RG", thr=6, raim=S_), bow("RG d.2 t8", .2, close="RG", thr=8, raim=S_)])]
run(jobs, k)
