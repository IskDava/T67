from collections import Counter
import json
import random

with open("train/output_merge.txt") as f:
    knowledge: list = f.read().split()

print("Started!")

prompt: str = input("Start with a word: ")
n = int(input("Depth? "))

for _ in range(n):
    if prompt not in knowledge:
        raise ValueError(f"I don't have \"{prompt}\" in my knowledge")

    indicies = [i for i, el in enumerate(knowledge) if el == prompt]

    possibilities = [knowledge[i + 1] for i in indicies]
    count = Counter(possibilities).most_common(len(possibilities))
    res = count[0][0]
    print(random.choice(possibilities), end=' ')

    prompt = res

print()