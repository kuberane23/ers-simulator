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

for name, deploy_power_W in strategies.items():
    r = results[name]
    requested_J = deploy_power_W * acceleration_time_s
    unmet_J = requested_J - r["deployed_J"]

    print(name)
    print("  Energy recovered (J):", round(r["recovered_J"]))
    print("  Energy deployed (J):", round(r["deployed_J"]))
    print("  Unmet request (J):", round(unmet_J))
    print("  Motor loss (J):", round(r["motor_loss_J"]))
    print("  Final SOC (%):", r["final_soc_percent"])
    print("  Lowest SOC (%):", min(r["soc_percent"]))
    print()