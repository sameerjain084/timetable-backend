import random

DAYS = ["Monday", "Tuesday", "Wednesday", "Thursday", "Friday", "Saturday"]
PERIODS = [1, 2, 3, 4, 5, 6, 7, 8]

def generate_chromosome(subjects, faculty, rooms):
    chromosome = []
    for subject in subjects:
        gene = {
            "subject": subject["name"],
            "faculty": random.choice(faculty)["name"],
            "room": random.choice(rooms)["number"],
            "day": random.choice(DAYS),
            "period": random.choice(PERIODS)
        }
        chromosome.append(gene)
    return chromosome

def calculate_fitness(chromosome):
    conflicts = 0
    for i in range(len(chromosome)):
        for j in range(i + 1, len(chromosome)):
            a, b = chromosome[i], chromosome[j]
            same_slot = a["day"] == b["day"] and a["period"] == b["period"]
            if same_slot:
                if a["room"] == b["room"]:      # room clash
                    conflicts += 1
                if a["faculty"] == b["faculty"]: # faculty overlap
                    conflicts += 1
    return 1 / (1 + conflicts)  # higher = better

def crossover(parent1, parent2):
    point = len(parent1) // 2
    return parent1[:point] + parent2[point:]

def mutate(chromosome, faculty, rooms, rate=0.1):
    for gene in chromosome:
        if random.random() < rate:
            gene["day"] = random.choice(DAYS)
            gene["period"] = random.choice(PERIODS)
            gene["room"] = random.choice(rooms)["number"]
    return chromosome

def run_genetic_algorithm(subjects, faculty, rooms,
                           generations=100, population_size=50):
    # Initial population
    population = [generate_chromosome(subjects, faculty, rooms)
                  for _ in range(population_size)]

    for gen in range(generations):
        # Sort by fitness
        population = sorted(population,
                            key=lambda c: calculate_fitness(c),
                            reverse=True)

        # Keep top 50%
        survivors = population[:population_size // 2]

        # Breed next generation
        children = []
        for i in range(0, len(survivors) - 1, 2):
            child = crossover(survivors[i], survivors[i + 1])
            child = mutate(child, faculty, rooms)
            children.append(child)

        population = survivors + children

    best = population[0]
    return best