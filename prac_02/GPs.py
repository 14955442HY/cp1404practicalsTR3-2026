import random

def main():
    population = 1000
    print("Welcome to the Gopher Population Simulator!")
    print(f"Starting population: {population}")
    for year in range(1, 11):
        print(f"Year {year}")
        print()
        born = calculate_births(population)
        died = calculate_deaths(population)
        population = population + born - died
        print(f"{born} gophers were born. {died} died.")
        print(f"Population: {population}")
        
def calculate_births(population):
    return int(population * random.uniform(0.10, 0.20))
def calculate_deaths(population):
    return int(population * random.uniform(0.05, 0.25))

main()