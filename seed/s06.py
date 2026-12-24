from cluster import *; from g import *
import time
g = main()
print(show(g, 10,17,30,34))
L=Layout(); L.at('medium-electric-pole', 21, 24); print(L.paste(g)); run(g,.3); print(autowire(g))
g.lua("local s=game.surfaces.nauvis local p=s.find_entities_filtered{name='medium-electric-pole',position={18.5,28.5}}[1] if p then p.order_deconstruction('player') end")
run(g,.3); L=Layout(); L.at('requester-chest', 18, 28, request_filters=reqs({'copper-ore': 15, 'coal': 5})); print(L.paste(g)); 
print(recipe(g, 1, 28, 'iron-gear-wheel', 60))
t=time.time(); run(g,2); print('s/min', (time.time()-t)/2, autowire(g)); print(stock(g))
