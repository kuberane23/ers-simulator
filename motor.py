def motor_energy_demand_J(requested_power_W, time_s, max_power_W):
    power_used_W = min(requested_power_W, max_power_W)
    electrical_energy_J = power_used_W * time_s
    return electrical_energy_J