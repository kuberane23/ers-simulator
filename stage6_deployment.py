from battery import discharge_battery
from motor import motor_energy_demand_J

capacity_J = 4_000_000
min_energy_J = capacity_J * 0.10
stored_energy_J = 2_800_000          

motor_efficiency = 0.95
time_s = 5

demand_J = motor_energy_demand_J(300_000, time_s, 200_000)

delivered_J = discharge_battery(stored_energy_J, demand_J, min_energy_J)
shortfall_J = demand_J - delivered_J

stored_energy_J = stored_energy_J - delivered_J
soc_percent = stored_energy_J / capacity_J * 100

mechanical_energy_J = delivered_J * motor_efficiency

print("Electrical energy demanded (J):", demand_J)
print("Electrical energy delivered (J):", delivered_J)
print("Shortfall (J):", shortfall_J)
print("Mechanical energy at the wheels (J):", mechanical_energy_J)
print("SOC after deployment (%):", round(soc_percent, 2))