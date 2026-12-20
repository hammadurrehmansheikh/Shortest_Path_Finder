from collections import deque

CAMPUS_MAP = {
    "Main Gate": ["Reception"],
    "Reception": ["Main Gate", "I Block", "Cafeteria"],
    "I Block": ["Reception", "AI Lab"],
    "AI Lab": ["I Block", "J Block"],
    "J Block": ["AI Lab", "Library"],
    "Library": ["J Block", "Cafeteria"],
    "Cafeteria": ["Reception", "Library"],
}

def all_locations():
    """Return all campus locations in alphabetical order."""
    return sorted(CAMPUS_MAP.keys())

def shortest_path(graph, start, destination):
    """
    Find a route with the fewest connections using Breadth-First Search (BFS).
    Returns a list of locations, or None if no route exists.
    """
    if start not in graph or destination not in graph:
        return None

    queue = deque([[start]])
    visited = {start}

    while queue:
        path = queue.popleft()
        current = path[-1]

        if current == destination:
            return path

        for neighbour in graph.get(current, []):
            if neighbour not in visited:
                visited.add(neighbour)
                queue.append(path + [neighbour])

    return None
