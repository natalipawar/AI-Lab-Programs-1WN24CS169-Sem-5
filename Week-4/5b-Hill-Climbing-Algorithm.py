# Implement Hill Climbing Algorithm

def hill_climbing(graph, values, initial_state):

    if initial_state not in graph or initial_state not in values:
        print("Invalid initial state")
        return

    current = initial_state

    while graph[current]:

        best_neighbour = current

        for neighbour in graph[current]:
            if values[neighbour] > values[best_neighbour]:
                best_neighbour = neighbour

        if best_neighbour == current:
            break

        current = best_neighbour

    print("Final State:", current)
    print("Evaluation Value:", values[current])


# Graph
graph = {
    'A': ['B', 'C'],
    'B': ['D', 'E'],
    'C': ['F', 'G'],
    'D': [], 'E': [], 'F': [], 'G': []
}

# Evaluation values
values = {
    'A': 2, 'B': 4, 'C': 5,
    'D': 7, 'E': 6, 'F': 8, 'G': 9
}

initial_state = 'A'

hill_climbing(graph, values, initial_state)
