def audit_energy_usage(filename):
    room_totals = {}
    power_hogs = []
    with open(filename, "r") as file:
        for line in file:
            line = line.strip()
            parts = line.split(",")
            appliance = parts[0]
            room = parts[1]
            try:
                day_usage = float(parts[2])
                night_usage = float(parts[3])
            except:
                continue
            total_usage = day_usage + night_usage
            if room in room_totals:
                room_totals[room] += total_usage
            else:
                room_totals[room] = total_usage
            if total_usage > 10.0:
                power_hogs.append((appliance, total_usage))
    return room_totals, power_hogs
def save_energy_report(room_totals, power_hogs):
    with open("energy_report.txt", "w") as file:
        file.write("ROOM ENERGY CONSUMPTION (kWh)\n")
        file.write("----\n")
        for room in room_totals:
            file.write(f"{room}: {room_totals[room]}\n")
        file.write("\n")
        file.write("POWER HOGS (> 10 kWh)\n")
        file.write("----\n")
        for item in power_hogs:
            appliance = item[0]
            usage = item[1]
            file.write(f"{appliance} ({usage} kWh)\n")





room_totals, power_hogs = audit_energy_usage("energy_log.txt")
save_energy_report(room_totals, power_hogs)
           
           
           
    


