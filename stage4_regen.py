
def regen_energy_recovered(mass_kg, initial_speed_kmh, final_speed_kmh,
                           braking_time_s, efficiency, max_power_W):
    initial_speed_ms = initial_speed_kmh / 3.6
    final_speed_ms = final_speed_kmh / 3.6

    energy_lost_J = 0.5 * mass_kg * (initial_speed_ms ** 2 - final_speed_ms ** 2)

    efficiency_limit_J = energy_lost_J * efficiency

    power_limit_J = max_power_W * braking_time_s

    energy_recovered_J = min(efficiency_limit_J, power_limit_J)

    return energy_recovered_J


print(regen_energy_recovered(800, 250, 100, 4, 0.60, 200_000))
print(regen_energy_recovered(800, 250, 100, 10, 0.60, 200_000))