capacity_J = 4_000_000
starting_soc_percent = 50
min_soc_percent = 10
max_soc_percent = 100

stored_energy_J = capacity_J * starting_soc_percent / 100
min_energy_J = capacity_J * min_soc_percent / 100
max_energy_J = capacity_J * max_soc_percent / 100

print("Starting energy stored (J):", stored_energy_J)
print("Minimum energy allowed (J):", min_energy_J)
print("Maximum energy allowed (J):", max_energy_J)

# --- charging ---

energy_offered_J = 972_222

space_left_J = max_energy_J - stored_energy_J

if energy_offered_J > space_left_J:
    energy_accepted_J = space_left_J
else:
    energy_accepted_J = energy_offered_J

energy_refused_J = energy_offered_J - energy_accepted_J
stored_energy_J = stored_energy_J + energy_accepted_J
soc_percent = stored_energy_J / capacity_J * 100

print("Energy accepted (J):", energy_accepted_J)
print("Energy refused (J):", energy_refused_J)
print("New SOC (%):", round(soc_percent, 2))

# --- discharging (deployment) ---
energy_requested_J = 2_500_000

energy_available_J = stored_energy_J - min_energy_J

if energy_requested_J > energy_available_J:
    energy_delivered_J = energy_available_J
else:
    energy_delivered_J = energy_requested_J

shortfall_J = energy_requested_J - energy_delivered_J
stored_energy_J = stored_energy_J - energy_delivered_J
soc_percent = stored_energy_J / capacity_J * 100

print("Energy delivered (J):", energy_delivered_J)
print("Shortfall (J):", shortfall_J)
print("New SOC (%):", round(soc_percent, 2))