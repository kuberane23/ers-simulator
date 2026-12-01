# Formula 1-Style Energy Recovery System (ERS) Simulator

An educational Python simulation of a simplified ERS: energy is recovered
during braking, stored in a battery model and deployed through an electric
motor during acceleration. Built from scratch as a Electrical
Engineering learning project.

> All parameters are hypothetical and chosen for learning. They are not
> official Formula 1 specifications, and the model does not predict real lap times.

## Engineering objectives

- Understand how kinetic energy, electrical energy and power relate
- Model a battery with capacity, State of Charge (SOC) and operating limits
- Model regenerative braking with efficiency and power limits
- Model a motor with a power limit and conversion losses
- Compare energy-management strategies over a simulated lap


## System architecture

| File | Role |
| `battery.py` | Charge and discharge with capacity, minimum and maximum limits |
| `regen.py` | Kinetic energy lost in braking, with efficiency and power limits |
| `motor.py` | Requested power capped by the motor limit, converted to energy |
| `lap.py` | Splits the lap into five zones |
| `simulation.py` | Time-step simulation of one lap, returning histories and totals |

The `stageN_*.py` files are the step-by-step learning scripts.

## Technologies

Python 3, Matplotlib, Git and GitHub, developed in VS Code on Windows 11.


## Example results

Same lap, starting at 40% SOC, 200 kW regeneration in the braking zone.

| Strategy | Deployment power | Recovered (MJ) | Deployed (MJ) | Unmet request (MJ) | Motor loss (MJ) | Final SOC (%) |
|---|---|---|---|---|---|---|
| A Conservative | 100 kW | 0.80 | 1.20 | 0.00 | 0.06 | 30 |
| B Aggressive | 200 kW | 0.80 | 2.00 | 0.40 | 0.10 | 10 |
| C Balanced | 150 kW | 0.80 | 1.80 | 0.00 | 0.09 | 15 |

![SOC by strategy](images/strategy_soc.png)
![Energy deployed vs unmet](images/strategy_energy.png)

## Model assumptions

- 4 MJ battery, usable between 10% and 100% SOC
- Motor limit 200 kW, motor efficiency 95%
- Fixed 200 kW regeneration during the braking zone
- Lap of 30 s: acceleration 6 s, high speed 8 s, braking 4 s, cornering 6 s,
  acceleration 6 s
- Time step of 0.5 s

## Limitations

- No vehicle dynamics, so no lap-time prediction
- Regeneration in the lap uses a fixed power; `regen.py` is not yet linked to speed
- Only motor losses are counted; battery and regeneration conversion losses are not
- Constant efficiency, no temperature effects, no battery internal resistance

## Future improvements

- Link the regeneration model to a vehicle speed profile
- Add battery internal resistance and temperature effects
- Motor efficiency maps
- PID-based energy management
- Interactive dashboard
