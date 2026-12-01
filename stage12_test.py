from simulation import run_lap


def show_result(name, result):
    print(name, "recovered (J):", result["recovered_J"])
    print(name, "deployed (J):", result["deployed_J"])
    print(name, "final SOC (%):", result["final_soc_percent"])
    print(name, "lowest SOC (%):", min(result["soc_percent"]))
    print()


show_result("Run 1", run_lap(200_000, 200_000))

show_result("Run 2", run_lap(100_000, 200_000))

show_result("Run 3", run_lap(300_000, 200_000))

show_result("Run 4", run_lap(200_000, 200_000, 0.30))