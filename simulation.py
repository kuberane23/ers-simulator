from battery import charge_battery, discharge_battery
from motor import motor_energy_demand_J
from lap import get_zone


def run_lap(deploy_power_W, regen_power_W, start_soc_fraction=0.60,
            max_motor_power_W=200_000, motor_efficiency=0.95):
    capacity_J = 4_000_000
    min_energy_J = capacity_J * 0.10
    max_energy_J = capacity_J
    stored_energy_J = capacity_J * start_soc_fraction

    dt_s = 0.5
    number_of_steps = int(30 / dt_s)

    time_list_s = []
    soc_list_percent = []
    total_recovered_J = 0
    total_deployed_J = 0
    total_mechanical_J = 0
    total_motor_loss_J = 0

    time_list_s.append(0)
    soc_list_percent.append(round(stored_energy_J / capacity_J * 100, 2))

    for step in range(number_of_steps):
        time_s = step * dt_s
        zone = get_zone(time_s)

        if zone == "acceleration 1" or zone == "acceleration 2":
            energy_J = motor_energy_demand_J(deploy_power_W, dt_s, max_motor_power_W)
            delivered_J = discharge_battery(stored_energy_J, energy_J, min_energy_J)
            stored_energy_J = stored_energy_J - delivered_J
            total_deployed_J = total_deployed_J + delivered_J
            total_mechanical_J = total_mechanical_J + delivered_J * motor_efficiency
            total_motor_loss_J = total_motor_loss_J + delivered_J * (1 - motor_efficiency)
        elif zone == "braking":
            energy_J = regen_power_W * dt_s
            accepted_J = charge_battery(stored_energy_J, energy_J, max_energy_J)
            stored_energy_J = stored_energy_J + accepted_J
            total_recovered_J = total_recovered_J + accepted_J

        soc_percent = stored_energy_J / capacity_J * 100
        time_list_s.append(time_s + dt_s)
        soc_list_percent.append(round(soc_percent, 2))

    return {
        "time_s": time_list_s,
        "soc_percent": soc_list_percent,
        "recovered_J": total_recovered_J,
        "deployed_J": total_deployed_J,
        "mechanical_J": total_mechanical_J,
        "motor_loss_J": total_motor_loss_J,
        "final_soc_percent": soc_list_percent[-1],
    }