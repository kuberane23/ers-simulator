def get_zone(time_s):
    if time_s < 6:
        return "acceleration 1"
    elif time_s < 14:
        return "high speed"
    elif time_s < 18:
        return "braking"
    elif time_s < 24:
        return "cornering"
    else:
        return "acceleration 2"


def zone_power_W(zone):
    if zone == "acceleration 1" or zone == "acceleration 2":
        return 200_000
    elif zone == "braking":
        return -200_000
    else:
        return 0