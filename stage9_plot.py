import matplotlib.pyplot as plt
from battery import charge_battery

capacity_J = 4_000_000
max_energy_J = capacity_J
stored_energy_J = capacity_J * 0.50

dt_s = 0.5
regen_power_W = 200_000
number_of_steps = 8

time_list_s = []
soc_list_percent = []

for step in range(number_of_steps):
    time_s = step * dt_s
    energy_offered_J = regen_power_W * dt_s
    accepted_J = charge_battery(stored_energy_J, energy_offered_J, max_energy_J)
    stored_energy_J = stored_energy_J + accepted_J
    soc_percent = stored_energy_J / capacity_J * 100

    time_list_s.append(time_s)
    soc_list_percent.append(round(soc_percent, 2))

plt.plot(time_list_s, soc_list_percent, marker="o", label="Battery SOC")
plt.title("Battery SOC during a braking zone (hypothetical values)")
plt.xlabel("Time (s)")
plt.ylabel("State of Charge (%)")
plt.grid(True)
plt.legend()
plt.savefig("soc_vs_time.png")
plt.show()