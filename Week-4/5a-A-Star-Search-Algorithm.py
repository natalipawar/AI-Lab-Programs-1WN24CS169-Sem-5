# Implement A* Search Algorithm

import heapq

def astar(graph, heuristic, start, goal):

    if start not in graph or goal not in graph:
        print("Invalid start or goal node")
        return

    pq = [(heuristic[start], start)]
    g = {start: 0}
    parent = {start: None}
    visited = set()

    while pq:
        f, current = heapq.heappop(pq)

        if current in visited:
            continue

        visited.add(current)

        if current == goal:
            path = []
            node = goal

            while node is not None:
                path.append(node)
                node = parent[node]

            path.reverse()
            print("Path:", " -> ".join(path))
            print("Total Cost:", g[goal])
            return

        for neighbour, cost in graph[current].items():
            new_g = g[current] + cost

            if neighbour not in g or new_g < g[neighbour]:
                g[neighbour] = new_g
                parent[neighbour] = current
                new_f = new_g + heuristic[neighbour]
                heapq.heappush(pq, (new_f, neighbour))

    print("No path exists")


# Graph
graph = {
    'A': {'B': 1, 'C': 2, 'H': 7},
    'B': {'D': 4, 'E': 6},
    'C': {'F': 3, 'G': 2},
    'D': {'E': 7},
    'E': {},
    'F': {'H': 1},
    'G': {'H': 2},
    'H': {}
}

# Heuristic values
heuristic = {
    'A': 5, 'B': 3, 'C': 4, 'D': 2,
    'E': 6, 'F': 3, 'G': 1, 'H': 0
}

start = 'A'
goal = 'H'

astar(graph, heuristic, start, goal)
