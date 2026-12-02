def find(parent, x):
    while parent[x] != x:
        parent[x] = parent[parent[x]]  
        x = parent[x]
    return x


def union(parent, a, b):
    ra, rb = find(parent, a), find(parent, b)
    if ra == rb:
        return False                   
    parent[ra] = rb
    return True


def plan_cables(buildings, edges):
    parent = {b: b for b in buildings}
    chosen, total = [], 0

    for a, b, cost in sorted(edges, key=lambda e: e[2]):   
        if union(parent, a, b):
            chosen.append((a, b, cost))
            total += cost
            if len(chosen) == len(buildings) - 1:          
                break
    return chosen, total


