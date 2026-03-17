import random
from tabulate import tabulate

loot = [
    ("Common Sword", 0.6),
    ("Rare Sword", 0.25),
    ("Epic Sword", 0.1),
    ("Legendary Sword", 0.05)
]

def roll():
    r = random.random()
    cumulative = 0
    for item, chance in loot:
        cumulative += chance
        if r <= cumulative:
            return item

def simulate(n=1000):
    results = {}
    for _ in range(n):
        item = roll()
        results[item] = results.get(item, 0) + 1
    table = [(k, v) for k, v in results.items()]
    print(tabulate(table, headers=["Item", "Count"]))

if __name__ == "__main__":
    simulate()
