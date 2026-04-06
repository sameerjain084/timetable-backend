def calculate_fitness(chromosome):
    conflicts = 0
    for i in range(len(chromosome)):
        for j in range(i + 1, len(chromosome)):
            a, b = chromosome[i], chromosome[j]
            same_slot = a["day"] == b["day"] and a["period"] == b["period"]
            if same_slot:
                if a["room"] == b["room"]:
                    conflicts += 1
                if a["faculty"] == b["faculty"]:
                    conflicts += 1
    return 1 / (1 + conflicts)