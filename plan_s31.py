from prog import *
from s16g import guns
if __name__ == "__main__": open("s31.plan", "w").write(f"""# the ship mended (three crushers, seven poles) and loaded with a silo for Vulcanus; the workshop's rules rest, its machines work by hand
from s30go
{standing()}{guns()}{LIM}{SHELF}on robs repeat 5m when have logistic-robot >= 5 do carry logistic-robot 5 in @8,8 --name roboport
[ at +60m
  save s31a
  at +60m
  save s31b
  at +120m
  save s31c
  at +120m
  save s31d ]
end +30h
""")
