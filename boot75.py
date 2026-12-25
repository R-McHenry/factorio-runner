# from b74x, the eastern drills off again with 6,700 plates in store: calm. Rounds first, the red circuit benches and the eastern iron back, then research goes on
LIB3=True; s_=open('boot65.py').read(); exec(s_[:s_.index("adv=lambda e:")])
DROP=far; hush(); g.say('drills off',g.lua("local n=0 for _,e in pairs(s.find_entities_filtered{name={'small-electric-pole','medium-electric-pole'},force=f,area={{262,-120},{340,-30}}}) do e.order_deconstruction(f) n=n+1 end rcon.print(n)")); g.run(40); EXTRA={}; auto=stoke if False else (lambda:st()); Q=['physical-projectile-damage-3','weapon-shooting-speed-3','laser-weapons-damage-1','laser-shooting-speed-1','physical-projectile-damage-4','laser-weapons-damage-2']
def queue(): g.lua("f.research_queue={"+','.join(f"'{t}'" for t in Q if not g.done(t))+"}")
queue(); labpacks(g,'space-science-pack',200); info('start'); SAFE=lambda e:e['n'] in('gun-turret','small-electric-pole','roboport')
guard_=[(240,-52,1),(92,-34,1),(100,-38,1),(-14,-62,1),(150,72,1)]; k=0
while k<int(os.environ.get('TURNS','40')):
    k+=1; lack,m=fix(); S=g.stock(); c_=S.get('construction-robot',0)
    if c_: g.carry('construction-robot',min(25,c_),91,-15)
    w_=Counter({'firearm-magazine':300 if S.get('iron-plate',0)>1500 else 0,'piercing-rounds-magazine':150})
    w_.update({q:min(v,15) for q,v in lack.items() if q not in('rocket-silo','cargo-landing-pad') and not (q=='roboport' and S.get('advanced-circuit',0)<45)})
    if S.get('iron-plate',0)>2500: w_['military-science-pack']=100; w_['construction-robot']=10 if total('construction-robot')<100 else 0; w_['laser-turret']=4
    shop.make({q:v for q,v in w_.items() if v},idle=st,limit=220); n_=g.stock().get('military-science-pack',0)
    if n_>=40: labpacks(g,'military-science-pack',n_)
    if S.get('stone-brick',0)<300 and k%4==1: shop.fetch({'stone-brick':700})
    lay(guard_); queue(); hush(); info(k,'lack',dict(lack),'gone',sum(m.values()),g.queue()); g.save('b75'+'wxyz'[k%4])
g.save('b75')
