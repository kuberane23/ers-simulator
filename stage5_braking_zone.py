from battery import charge_battery
from regen import regen_energy_recovered

capacity_J = 4_000_000
max_energy_J = capacity_J * 1.00
stored_energy_J = capacity_J * 0.50

recovered_J = regen_energy_recovered(800, 250, 100, 4, 0.60, 200_000)

accepted_J = charge_battery(stored_energy_J, recovered_J, max_energy_J)

stored_energy_J = stored_energy_J + accepted_J
soc_percent = stored_energy_J / capacity_J * 100

print("Energy recovered by regen (J):", recovered_J)
print("Energy accepted by battery (J):", accepted_J)
print("SOC after braking (%):", round(soc_percent, 2))