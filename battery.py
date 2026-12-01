def charge_battery(stored_energy_J, energy_offered_J, max_energy_J):
    space_left_J = max_energy_J - stored_energy_J

    if energy_offered_J > space_left_J:
        energy_accepted_J = space_left_J
    else:
        energy_accepted_J = energy_offered_J

    return energy_accepted_J



def discharge_battery(stored_energy_J, energy_requested_J, min_energy_J):
    energy_available_J = stored_energy_J - min_energy_J

    if energy_requested_J > energy_available_J:
        energy_delivered_J = energy_available_J
    else:
        energy_delivered_J = energy_requested_J

    return energy_delivered_J