# Game math you can run offline

Four calculations for portal coordinates, smelting lines, money routes and timed races. Each example uses Python 3.8+ and the standard library. [Download the examples](https://github.com/foxcss/game-math-examples/archive/refs/heads/main.zip), unzip and run the commands inside the extracted folder.

## Minecraft · Where does a negative coordinate land?

```sh
python3 game_math.py portal -241 104
python3 game_math.py portal -240 104
```

Moving one block east takes the Nether target from **(−31, 13)** to **(−30, 13)**. Dividing −241 by eight gives −30.125. Rounding down gives −31. Truncating toward zero would put the first target a block too far east.

The first Overworld anchor is (−248, 104). All eight X positions from −248 through −241 share that Nether X. The anchor gives the low corner of the 8 × 8 area. Nearby portals and terrain can change the actual arrival point.

[Check another pair of coordinates in GameAtlas](https://gameatlas-guides.pages.dev/minecraft/nether-portal-coordinates-calculator/)

## Factorio · How many furnaces can I replace at once?

```sh
python3 game_math.py iron 7.5
python3 game_math.py iron 15
```

A stone furnace takes 3.2 seconds per iron plate in this model. A steel furnace works twice as fast. With enough ore, fuel and unloading capacity, you can use the following counts.

| Plates per second | All stone | All steel |
| ---: | ---: | ---: |
| 7.5 | 24 | 12 |
| 15 | 48 | 24 |

For a halfway upgrade, keep 24 stone furnaces and replace the other 24 with 12 steel. Each group delivers 7.5 plates per second.

For separate lines, pass the rate **per line**. Try `python3 game_math.py iron 1 --belts 3`. Three isolated lines need 12 stone furnaces because each line needs four. A shared line at three plates per second only needs ten. These calculations assume unmodified crafting speeds.

[Plan an iron smelting line in GameAtlas](https://gameatlas-guides.pages.dev/factorio/iron-smelting-ratio-calculator/)

## GTA · Can a lower hourly rate reach the goal sooner?

Suppose you have $3,800 and want $5,000. Route A nets $850 per trip and route B nets $1,400. These are illustrative amounts. Each trip pays at the end.

```sh
python3 game_math.py route 5000 3800
python3 game_math.py route 5000 3800 --a 1000 150 7 --b 1600 200 12
```

| Trip time | A needs two runs | B needs one run |
| --- | ---: | ---: |
| 5 min for A, 10 for B | 10 min | 10 min |
| Add 2 min of travel to each trip | 14 min | 12 min |

After travel, A still earns more per minute ($121.43 vs $116.67). **B gets you to the goal two minutes sooner** because you can stop after the first payout.

Use `--a` and `--b` with gross payout, expenses and total minutes per trip, in that order. Include the time spent getting back into position if you repeat the route. The calculation assumes identical trips and enough cash to cover costs.

[Compare your own money routes in ViceGuide](https://viceguide-4np.pages.dev/money-calculator/)

## Sim racing · Is a 55 L tank enough for 30 minutes?

```sh
python3 test_stint.py
```

With one reserve lap and a burn of 2.6 L per lap, the answer can change in a single second.

| Leader pace | Race laps | Fuel with reserve | With 55 L on board |
| --- | ---: | ---: | ---: |
| 90 s | 20 | 54.6 L | 0.4 L spare |
| 89 s | 21 | 57.2 L | 2.2 L short |

At 89 seconds the leader crosses the line at 29:40 and starts another lap. This model ends at the first crossing at or after expiry. Add any required extra lap or formation fuel separately. It assumes constant burn and no time lost in the pits. If you start full and cannot refuel, 55 / 22 = 2.50 L per lap is the largest average burn that preserves the reserve at the quicker pace.

[Compare both 55 L scenarios in Stintbay](https://stintbay-guide.pages.dev/#30,89,2.6,1,55~30,90,2.6,1,55) or edit the pace range in [the offline worksheet](test_stint.py). The worksheet uses exact fractions before rounding fuel up to a tenth of a litre.

## Check the examples

```sh
python3 -m unittest -v
```

I maintain the linked GameAtlas, ViceGuide and Stintbay tools. The Python examples run entirely offline.
