import matplotlib.pyplot as plt
from simulation import run_lap

strategies = {
    "A Conservative": 100_000,
    "B Aggressive": 200_000,
    "C Balanced": 150_000,
}
regen_power_W = 200_000
start_soc_fraction = 0.40
acceleration_time_s = 12

results = {}
for name, deploy_power_W in strategies.items():
    results[name] = run_lap(deploy_power_W, regen_power_W, start_soc_fraction)

plt.figure(figsize=(9, 5))
for name in results:
    plt.plot(results[name]["time_s"], results[name]["soc_percent"], label=name)

plt.axhline(y=10, color="red", linestyle="--", label="Minimum SOC")
plt.title("Battery SOC over one lap by strategy (hypothetical values)")
plt.xlabel("Time (s)")
plt.ylabel("State of Charge (%)")
plt.grid(True)
plt.legend()
plt.savefig("strategy_soc.png")

names = []
deployed_MJ = []
unmet_MJ = []
for name, deploy_power_W in strategies.items():
    requested_J = deploy_power_W * acceleration_time_s
    deployed_J = results[name]["deployed_J"]
    names.append(name)
    deployed_MJ.append(deployed_J / 1e6)
    unmet_MJ.append((requested_J - deployed_J) / 1e6)

plt.figure(figsize=(8, 5))
plt.bar(names, deployed_MJ, label="Energy deployed")
plt.bar(names, unmet_MJ, bottom=deployed_MJ, label="Unmet request")
plt.title("Energy deployed vs unmet request per lap (hypothetical values)")
plt.xlabel("Strategy")
plt.ylabel("Energy (MJ)")
plt.grid(True, axis="y")
plt.legend()
plt.savefig("strategy_energy.png")

plt.show()