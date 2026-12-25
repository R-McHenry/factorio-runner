# from b73: the base again, robots that carry two first. Rounds first, the red circuit benches and the eastern iron back, then research goes on
LIB3=True; s_=open('boot65.py').read(); exec(s_[:s_.index("adv=lambda e:")])
DROP=near; EXTRA={}; auto=stoke if False else (lambda:st()); Q=['utility-science-pack','productivity-module','railway','production-science-pack','speed-module','bulk-inserter','circuit-network','explosives','toolbelt','gate','lamp','heavy-armor','automobilism','stronger-explosives-1','quality-module','efficiency-module-2','landing-pad-unloading-bay']
def queue(): g.lua("f.research_queue={"+','.join(f"'{t}'" for t in [q for q in Q if not g.done(q)][:7])+"}")
queue(); labpacks(g,'space-science-pack',200); info('start'); g.carry('advanced-circuit',150,157,13,'out'); g.run(40); fix(); shop.make({'passive-provider-chest':8,'assembling-machine-2':5,'small-electric-pole':40},idle=st,limit=200)
SAFE=lambda e:e['n'] in('gun-turret','small-electric-pole','roboport')
guard_=[(256,-60,1),(270,-58,1),(284,-76,1),(92,-34,1),(100,-38,1),(-14,-62,1),(150,72,1)]; k=0
while k<int(os.environ.get('TURNS','40')):
    k+=1; LB=g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name='lab',force=f}) do if e.get_inventory(defines.inventory.lab_input).get_item_count('space-science-pack')<4 then n=n+1 end end rcon.print(n)"); int(LB)>4 and labpacks(g,'space-science-pack',200); lack,m=fix(); S=g.stock(); c_=S.get('construction-robot',0)
    if c_: g.carry('construction-robot',min(25,c_),91,-15)
    w_=Counter({'firearm-magazine':300 if S.get('iron-plate',0)>1500 else 0,'piercing-rounds-magazine':150})
    w_.update({q:min(v,15) for q,v in lack.items() if (q!='gun-turret' or S.get('iron-plate',0)>1500) and q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    if S.get('iron-plate',0)>2500: w_['military-science-pack']=60 if k%5==4 else 0; w_['construction-robot']=10 if total('construction-robot')<100 else 0; w_['laser-turret']=4
    shop.make({q:v for q,v in w_.items() if v},idle=st,limit=170); n_=g.stock().get('military-science-pack',0)
    if n_>=40: labpacks(g,'military-science-pack',n_)
    if S.get('stone-brick',0)<300 and k%4==1: shop.fetch({'stone-brick':700})
    if DROP is near and S.get('iron-plate',0)>7300:
        DROP=far; hush(); g.say('drills off',g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name={'small-electric-pole','medium-electric-pole'},force=f,area={{262,-120},{340,-30}}}) do e.order_deconstruction(f) n=n+1 end rcon.print(n)"))
    if DROP is far: hush()
    lay(guard_); queue(); blue(9) if k<6 else None; info(k,'lack',dict(lack),'gone',sum(m.values()),g.queue()); g.save('b79'+'wxyz'[k%4])
g.save('b79')
