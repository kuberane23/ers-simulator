import matplotlib.pyplot as plt
from battery import charge_battery, discharge_battery
from lap import get_zone, zone_power_W

capacity_J = 4_000_000
min_energy_J = capacity_J * 0.10
max_energy_J = capacity_J
stored_energy_J = capacity_J * 0.60
starting_energy_J = stored_energy_J

dt_s = 0.5
lap_time_s = 30
number_of_steps = int(lap_time_s / dt_s)

time_list_s = []
soc_list_percent = []
power_list_kW = []
total_recovered_J = 0
total_deployed_J = 0

for step in range(number_of_steps):
    time_s = step * dt_s
    zone = get_zone(time_s)
    power_W = zone_power_W(zone)
    energy_J = abs(power_W) * dt_s

    if power_W > 0:
        delivered_J = discharge_battery(stored_energy_J, energy_J, min_energy_J)
        stored_energy_J = stored_energy_J - delivered_J
        total_deployed_J = total_deployed_J + delivered_J
    elif power_W < 0:
        accepted_J = charge_battery(stored_energy_J, energy_J, max_energy_J)
        stored_energy_J = stored_energy_J + accepted_J
        total_recovered_J = total_recovered_J + accepted_J

    soc_percent = stored_energy_J / capacity_J * 100
    time_list_s.append(time_s)
    soc_list_percent.append(round(soc_percent, 2))
    power_list_kW.append(power_W / 1000)

print("Steps simulated:", len(time_list_s))
print("Total recovered (J):", total_recovered_J)
print("Total deployed (J):", total_deployed_J)
print("Final SOC (%):", soc_list_percent[-1])
print("Lowest SOC (%):", min(soc_list_percent))
print("Highest SOC (%):", max(soc_list_percent))
print("Energy balance check (J):",
      starting_energy_J + total_recovered_J - total_deployed_J - stored_energy_J)

fig, (ax1, ax2) = plt.subplots(2, 1, sharex=True, figsize=(9, 7))

ax1.plot(time_list_s, soc_list_percent, label="Battery SOC")
ax1.axhline(y=10, color="red", linestyle="--", label="Minimum SOC")
ax1.set_title("Battery SOC over one simulated lap (hypothetical values)")
ax1.set_ylabel("State of Charge (%)")
ax1.grid(True)
ax1.legend()

ax2.plot(time_list_s, power_list_kW, color="orange", label="Battery power")
ax2.axhline(y=0, color="black", linewidth=0.8)
ax2.set_title("Battery power (positive = deploying, negative = recovering)")
ax2.set_xlabel("Time (s)")
ax2.set_ylabel("Power (kW)")
ax2.grid(True)
ax2.legend()

plt.tight_layout()
plt.savefig("lap_soc_power.png")
plt.show()