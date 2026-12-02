#!/usr/bin/env python3

# Advent of Code 2026 Day 1 problem 1

from collections import Counter


def find_dups(input_txt):
    ids = dict()
    with open(input_txt, "r") as f:
        for uid in f:
            uid = uid.strip()
            if uid not in ids:
                ids[uid] = 0
            ids[uid] += 1
    return ids


def print_and_map_findings(list_of_three):
    product = 1
    for t in list_of_three:
        product = product * int(t[0])
        print(f"{t[0]} has {t[1]} occurances")
    print(f"Multiplied together they give {product}\n\n")


if __name__ == "__main__":
    ids = find_dups("input.txt")

    print("Part 1 - Most common ids\n")
    three_most = Counter(ids).most_common()[0:3]
    print_and_map_findings(three_most)

    print("Part 2 - Least common ids\n")
    three_least = Counter(ids).most_common()[:-4:-1]
    print_and_map_findings(three_least)
