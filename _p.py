from s21_fire import *
r=Run(log=False); S=ring_se(r); print(S.bill(), sorted(k[1:] for k in S.e if k[0][:5]=="flame"))
print(r.js("local o={} for _,e in pairs(game.surfaces.nauvis.find_entities_filtered{force='player',area={{186,74},{200,79}}}) do o[#o+1]=e.name..e.position.x..','..e.position.y end return o"))
