# The railway pieces

Right-hand traffic, lanes four tiles apart, one locomotive and two wagons. Each `.txt` is a blueprint string for Factorio 2.1.
Pictures: a letter stands for 2 by 2 tiles (`#` rail, `c` chain signal, `o` signal, `T` stop, `C` chest, `i` hand, `=` belt, `R` radar, `a d k` combinators, `O` tank, `p` pump).

## layby

One stopping track beside a lane, 58 tiles long. Chain signal before the fork, block signals behind it.

56 pieces, 60 by 8 tiles. 60 rail, 3 rail-chain-signal, 3 rail-signal.

```
 #############################
c#######o############c#######o
   #########################
      ##o#############c##
```

## depot-2

Two stopping tracks, both called `Depot`. Put more of them anywhere: trains choose a free one.

97 pieces, 76 by 12 tiles. 105 rail, 4 rail-chain-signal, 4 rail-signal, 2 train-stop.

```
 #####################################
c###########o############c###########o
   #################################
     #######o############Tc#######
       ##################T######
          ##o############Tc##
                         T
```

## loop

The end of a double line: the way out becomes the way in.

24 pieces, 46 by 30 tiles. 58 rail.

```
              ####
           #########
         #####    ###
       #####        ##
     #####          ###
   #####             ##
 #####               ##
 ##                   #
###                   #
######               ##
   #####             ##
     #####          ###
       #####        ##
         #####    ###
           #########
              ####
```

## tee

Three-way junction of double lines, all six turns, chain signals in, block signals out.

56 pieces, 33 by 21 tiles. 82 rail, 3 rail-chain-signal, 3 rail-signal.

```
 o##############c
 ###############
 ###############
c##############o
   ### ### ###
     #######
     #######
      ## ##
      ## ##
      o# #c
```

## shift-6

Moves a lane 24 tiles sideways round a lake or a cliff.

13 pieces, 52 by 26 tiles. 28 rail.

```
##
#####
  #####
    #####
      #####
        #####
          #####
            #####
              #####
                #####
                  #####
                    #####
                      #####
                         ##
```

## station-load

Pickup: always called `Load`. Its belt runs into twelve chests of twelve slots. It opens only when a full trainload waits and some Drop wants one. For another good change the item in its combinators.

117 pieces, 60 by 15 tiles. 60 rail, 13 transport-belt, 12 fast-inserter, 12 inserter, 12 steel-chest, 5 medium-electric-pole, 3 rail-chain-signal, 3 rail-signal.

```
 #############################
c#######o############c#######o
   #########################
      ##o###iiiiiii##Tc##
           +CCCCCCC+ T
            =======ada
                    RR
                    RR
```

## station-drop

Delivery of one good: `Drop [item=...]`. Empties two wagons onto two joined belts (a full belt) and tells the radars how many trains it can take.

129 pieces, 60 by 15 tiles. 60 rail, 26 transport-belt, 12 fast-inserter, 12 inserter, 12 steel-chest, 5 medium-electric-pole, 3 rail-chain-signal, 3 rail-signal.

```
 #############################
c#######o############c#######o
   #########################
      ##o###iiiiiii##Tc##
           +CCCCCCCk T
           ======== aa
           =        RR
                    RR
```

## tank-station-load

The same stop for a fluid: pumps, six tanks, the same combinators. Always called `Load fluid`.

94 pieces, 60 by 15 tiles. 60 rail, 18 pipe, 6 storage-tank, 5 medium-electric-pole, 3 rail-chain-signal, 3 rail-signal, 3 arithmetic-combinator, 2 pump.

```
 #############################
c#######o############c#######o
   #########################
      ##o####p###p###Tc##
         --+-p-+-p++ T
         OOOOOOOOOOada
         OOOOOOOOOO RR
                    RR
```

## tank-station-drop

`Drop [fluid=...]`: takes 100,000 off two tank wagons in forty seconds.

93 pieces, 60 by 15 tiles. 60 rail, 18 pipe, 6 storage-tank, 5 medium-electric-pole, 3 rail-chain-signal, 3 rail-signal, 3 arithmetic-combinator, 2 pump.

```
 #############################
c#######o############c#######o
   #########################
      ##o####p###p###Tc##
         --+-p-+-p+k T
         OOOOOOOOOO aa
         OOOOOOOOOO RR
                    RR
```

## fuel-stop

`Fuel`: coal off a belt into the locomotive; trains come by themselves below 25 pieces.

65 pieces, 60 by 9 tiles. 60 rail, 5 transport-belt, 3 rail-chain-signal, 3 rail-signal, 2 fast-inserter, 1 train-stop, 1 medium-electric-pole.

```
 #############################
c#######o############c#######o
   #########################
      ##o##########iiTc##
                  ===T
```

## cargo-train

The one kind of train: group `Cargo`, timetable `Load` (full), `Depot`; interrupts Deliver (wildcard) and Refuel. Copy it as often as you like.

15 pieces, 24 by 2 tiles. 12 rail, 2 cargo-wagon, 1 locomotive.

```
   ?  ??  ?
############
   ?  ??  ?
```

## tank-train

The other kind: group `Tank`, the same timetable with the fluid wildcard. Interrupts are shared by NAME in the whole game: hence `Deliver fluid` beside `Deliver`.

15 pieces, 24 by 2 tiles. 12 rail, 2 fluid-wagon, 1 locomotive.

```
   ?  ??  ?
############
   ?  ??  ?
```
