import re; s=open('boot28.py').read(); exec(compile(s[:s.index("calm();")],'boot28','exec'))
from lasers import *; import lasers
# laser turrets for the north: twenty circuits each lie in stock, twelve batteries each from the works
calm(); g.lua("for _,e in pairs(s.find_entities_filtered{type='item-request-proxy',area={{-60,-260},{120,-110}}}) do e.destroy() end")
N=32
shop.make({'laser-turret':N,'small-electric-pole':40},idle=st,limit=3000); g.say('lasers',g.stock().get('laser-turret'),'batteries',g.stock().get('battery')); info(); g.save('b30a')
N_.send({'laser-turret':min(N,g.stock().get('laser-turret',0)),'small-electric-pole':30}); N_.settle(45); info('ready'); g.save('b30b')
