from lap import get_zone

for time_s in [0, 5, 6, 13, 14, 17, 20, 29]:
    print(time_s, "s ->", get_zone(time_s))