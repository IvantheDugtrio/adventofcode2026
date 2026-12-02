#!/usr/bin/env python3

# Day 2 robot wayfinding

path = ['r','o','y','g','b','v']

def distance_to_next_pt(current_pt, next_pt):
    distance_traveled = 0
    current_idx = path.index(current_pt)
    next_idx = path.index(next_pt)
    distance_traveled = next_idx - current_idx
    if distance_traveled < 1:
        distance_traveled += 6
    return distance_traveled


def max_distance(waypoints):
    order = ['r'] + path[:-6:-1]
    return sorted(waypoints, key=lambda x: order.index(x))


if __name__ == "__main__":
    with open("input.txt", "r") as f:
        for line in f:
            waypoints = list(line.strip())

    waypoints = max_distance(waypoints)
    distance_traveled = 0
    for idx,pt in enumerate(waypoints):
        if idx == 0:
            current_pt = 'r'
        else:
            current_pt = waypoints[idx-1]
        distance_traveled += distance_to_next_pt(current_pt, pt)
    print(f"Distance traveled: {distance_traveled}")

