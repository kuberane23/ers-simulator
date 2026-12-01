from simulation import run_lap


def show_result(name, result):
    print(name, "deployed (J):", round(result["deployed_J"]))
    print(name, "mechanical (J):", round(result["mechanical_J"]))
    print(name, "motor loss (J):", round(result["motor_loss_J"]))
    print(name, "final SOC (%):", result["final_soc_percent"])
    print()


show_result("Run 1 (200 kW)", run_lap(200_000, 200_000))
show_result("Run 2 (100 kW)", run_lap(100_000, 200_000))
show_result("Run 3 (300 kW)", run_lap(300_000, 200_000))
show_result("Run 4 (200 kW, 30% start)", run_lap(200_000, 200_000, 0.30))