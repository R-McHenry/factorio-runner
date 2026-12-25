from look import *
from cycle import *
from s41_coal_swap import heal_trains, free_coal, feed_low
print('  coal', free_coal(), feed_low(6, 40))
print('  waiting trains',heal_trains())
cycle(1.5,reach=110,need=420); save("auto")
print("  ",furnaces(),jl("R={} for _,l in pairs(S.find_entities_filtered{type='lab'}) do local k=(l.position.x<100 and 'home' or 'blue')..l.status R[k]=(R[k] or 0)+1 end"))
p_=plant(); print("  ",p_["boilers"],p_["steam"],p_["belt"],"home:",lua("local n=0 for _,e in pairs(S.find_entities_filtered{name='boiler',area={{-103,-40},{-45,32}}}) do n=n+e.get_fuel_inventory().get_item_count() end P(n)"))
print("  ",stock("flying-robot-frame","electric-engine-unit","engine-unit","productivity-module","advanced-circuit","electronic-circuit","plastic-bar","gun-turret","splitter","coal","rocket-fuel"))
L=lack(); print("  ",{k:v for k,v in L.items() if not k.split()[1] in("0","50","-150","-100","-50")})
print("  ",flows()); print("  ",far_ghosts()[:8],clusters(110))
print("  odd trains",jl("R={} for _,t in pairs(game.train_manager.get_trains{surface=S}) do if t.manual_mode or #t.carriages<4 or t.state==2 then R[#R+1]={t.group,#t.carriages,t.state,t.front_stock.position.x,t.front_stock.position.y} end end"),{k:v.get('coal') for k,v in goods().items() if v and v.get('coal')},hungry(12))
print('  fed', feed_low(6, 40))
from s41_coal_swap import rails_first; print('  rails missing', rails_first())
