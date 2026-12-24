from s15_silo import *
r=Run(); print(r.stock("roboport"),r.stock("passive-provider-chest"),r.stock("train-stop")); S=plastic_bay(r); r.go(60*SEC); print(r.refused(S), r.ghosts()); limits(r)
