mass_kg = 800
initial_speed_kmh = 250
final_speed_kmh = 100
recovery_efficiency = 0.60

initial_speed_ms = initial_speed_kmh / 3.6
final_speed_ms = final_speed_kmh / 3.6

initial_energy_J = 0.5 * mass_kg * initial_speed_ms ** 2
final_energy_J = 0.5 * mass_kg * final_speed_ms ** 2

energy_lost_J = initial_energy_J - final_energy_J
energy_recovered_J = energy_lost_J * recovery_efficiency

print("Initial speed (m/s):", round(initial_speed_ms, 2))
print("Final speed (m/s):", round(final_speed_ms, 2))
print("Energy lost by car (J):", round(energy_lost_J))
print("Energy lost by car (MJ):", round(energy_lost_J / 1e6, 3))
print("Energy recovered (J):", round(energy_recovered_J))
print("Energy recovered (MJ):", round(energy_recovered_J / 1e6, 3))