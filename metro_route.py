def fastest_route(graph, start, goal):
    dist = {s: float("inf") for s in graph}
    prev = {}
    dist[start] = 0
    visited = set()

    while len(visited) < len(graph):
        
        current = None
        for s in graph:
            if s not in visited and (current is None or dist[s] < dist[current]):
                current = s
        if current is None or dist[current] == float("inf"):
            break                                  
        if current == goal:
            break
        visited.add(current)

        for neighbor, minutes in graph[current].items():
            if dist[current] + minutes < dist[neighbor]:
                dist[neighbor] = dist[current] + minutes
                prev[neighbor] = current

    return build_path(prev, start, goal), dist[goal]



def fewest_stops_route(graph, start, goal):
    prev = {}
    seen = {start}
    queue = [start]

    while queue:
        current = queue.pop(0)
        if current == goal:
            break
        for neighbor in graph[current]:
            if neighbor not in seen:
                seen.add(neighbor)
                prev[neighbor] = current
                queue.append(neighbor)

    path = build_path(prev, start, goal)
    return path, len(path) - 1 if path else None


def build_path(prev, start, goal):
    if goal != start and goal not in prev:
        return []                                  
    path = [goal]
    while path[-1] != start:
        path.append(prev[path[-1]])
    return path[::-1]