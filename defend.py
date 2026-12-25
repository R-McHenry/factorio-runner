"""The robots get a short list: only the first things missing of the defence, nearest the oil first; all other ghosts wait (repair lays them again).
python challenge/defend.py MINUTES [WIDTH]     the drawing is taken from s42, s43, s44's own code and kept in challenge/defence.json"""
import sys; sys.path[:0]=['challenge/seed','challenge/lib','challenge','.']
from cluster import *; from g import *; import os, json, math, milpacks
import pierce, mall, rocket, stardo, balance
PIERCE=int(os.environ.get("PIERCE","70"))
F='challenge/defence.json'
def drawing():
    """line and forts, drawn on bare ground as they were laid"""
    import s42, s43, s44
    if os.path.exists(F): return json.load(open(F))
    raise SystemExit('no defence.json: python challenge/defend.py take')
def take(g):
    """the drawing read back from the game: what stands or is asked for of the ring"""
    t=json.loads(g.lua("""local s=game.surfaces.nauvis local o={} for _,a in pairs{{{18,-13},{51,-11}},{{49,-13},{52,101}},{{50,99},{119,102}},{{112,100},{124,412}},{{112,390},{650,426}},{{619,150},{650,426}},{{624,-104},{640,150}}} do
 for _,e in pairs(s.find_entities_filtered{area=a,force='player'}) do local n=e.name=='entity-ghost' and e.ghost_name or e.name if n=='pipe' or n=='pipe-to-ground' or n=='flamethrower-turret' or (n=='gun-turret' and (e.position.y>390 or e.position.x>619)) then o[#o+1]={n,e.position.x,e.position.y,e.direction} end end end rcon.print(helpers.table_to_json(o))"""))
    u={(n,x,y):d for n,x,y,d in t}; R=[]
    def dist(x,y): return (y+13 if x<52 and y<100 else 113+x-50 if y<102 and x<124 else 180+y-100 if x<124 and y<404 else 490+x-118 if y>=402 and x<624 else 1000+404-y if y<404 else 1005)
    for (n,x,y),d in u.items(): R.append([n,x,y,d,dist(x,y)-(5000 if n=='gun-turret' else 0)])
    R.sort(key=lambda r:r[4]); json.dump(R,open(F,'w')); print('taken',len(R),{k:sum(r[0]==k for r in R) for k in {r[0] for r in R}})
STEP="""local DROP=%s local s=game.surfaces.nauvis local D=helpers.json_to_table([==[%s]==]) local K={['requester-chest']=1,['passive-provider-chest']=1,['fast-inserter']=1,['medium-electric-pole']=1,['big-electric-pole']=1,roboport=1,pump=1,['train-stop']=1}
local want={} local have={} for _,i in pairs{'pump','pipe','pipe-to-ground','flamethrower-turret','gun-turret'} do have[i]=0 for _,n in pairs(game.forces.player.logistic_networks.nauvis) do have[i]=have[i]+n.get_item_count(i) end end
local miss,laid=0,0 local M={} for _,d in ipairs(D) do if not s.find_entity(d[1],{d[2],d[3]}) and not (d[1]=='pipe' and s.count_entities_filtered{name='flamethrower-turret',position={d[2],d[3]}}>0) and not (d[1]=='gun-turret' and s.count_entities_filtered{name='laser-turret',position={d[2],d[3]}}+s.count_entities_filtered{name='entity-ghost',ghost_name='laser-turret',position={d[2],d[3]}}>0) then miss=miss+1 M[d[1]]=(M[d[1]] or 0)+1 if laid<%d and have[d[1]]>0 then have[d[1]]=have[d[1]]-1 laid=laid+1 want[d[1]..d[2]..','..d[3]]=d end end end
local other=0 for _,e in pairs(s.find_entities_filtered{name='entity-ghost'}) do local k=e.ghost_name..e.position.x..','..e.position.y if want[k] then want[k]=nil elseif DROP and not K[e.ghost_name] and not e.ghost_type:find('rail') then e.destroy() other=other+1 end end
for _,d in pairs(want) do local a={name='entity-ghost',inner_name=d[1],position={d[2],d[3]},direction=d[4],force='player'} local g=s.create_entity(a)
 if g and d[1]=='gun-turret' then g.insert_plan={{id={name='piercing-rounds-magazine'},items={in_inventory={{inventory=1,stack=0,count=10}}}}} end end
local n=game.forces.player.logistic_networks.nauvis local r=0 for _,x in pairs(n) do r=r+x.all_construction_robots end
rcon.print('missing '..miss..' '..serpent.line(M)..' laid '..laid..' other ghosts dropped '..other..' robots '..r)"""
if __name__=='__main__':
    g=main()
    if sys.argv[1]=='take': take(g); sys.exit()
    os.environ['NOSTOP']='1'; D=drawing(); n=int(sys.argv[1]); w=int((sys.argv+['x',50])[2]) if len(sys.argv)>2 else 50
    for i in range(n):
        import subprocess
        if i%2==0: subprocess.run([sys.executable,'challenge/lib/flush.py'],stdout=subprocess.DEVNULL)
        print(g.lua(STEP%('false' if os.environ.get('KEEP') else 'true',json.dumps(D),w)).strip(),flush=True)
        if i%2==0: print(pierce.swap(g,PIERCE)); queue(g)
        if i%4==3:
            try: print(bridge(g))
            except ValueError: print('bridge: no room for a pole')
        rocket.feed_silo(g,20); balance.ask(g)
        if i%2: print(stardo.step(g)[:250]); milpacks.deal(g,8,"space-science-pack",6,3)
        run(g,1)
        if guard(g)<1500: print('!!! coal: stopped'); break
