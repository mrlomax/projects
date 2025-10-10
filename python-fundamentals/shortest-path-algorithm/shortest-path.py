def shortest_path(graph: dict, start: str, target: str = '') -> tuple[dict, dict]:
    """Finds the shortest path from a start node to all other nodes in a graph.

    This function implements Dijkstra's algorithm to find the shortest path
    in a weighted, undirected graph. It calculates distances and reconstructs
    the path of nodes.

    Args:
        graph (dict): A dictionary representing the graph, where keys are node
            names and values are lists of tuples `(neighbor, weight)`.
        start (str): The starting node for the algorithm.
        target (str, optional): If specified, prints the path only for this
            target node. Otherwise, prints paths for all nodes.
            Defaults to ''.

    Returns:
        tuple[dict, dict]: A tuple containing two dictionaries:
            - The first dictionary holds the shortest distances from the start
              node to all other nodes.
            - The second dictionary holds the list of nodes forming the
              shortest path to each node.
    """
    unvisited = list(graph)
    distances = {
        node: 0 if node == start 
        else float('inf') for node in graph
    }
    paths = {node: [] for node in graph}
    paths[start].append(start)

    while unvisited:
        current = min(unvisited, key=distances.get)

        for neighbor, weight in graph[current]:
            if weight + distances[current] < distances[neighbor]:
                distances[neighbor] = weight + distances[current]
                paths[neighbor] = paths[current] + [neighbor]

        unvisited.remove(current)
    
    targets_to_print = [target] if target else graph

    for node in targets_to_print:
        if node == start:
            continue
        print(f'\n{start}-{node} distance: {distances[node]}\nPath: {" -> ".join(paths[node])}')

    return distances, paths

def main():
    """Defines a sample graph and runs the shortest_path algorithm."""
    my_graph = {
        'A': [('B', 5), ('C', 3), ('E', 11)],
        'B': [('A', 5), ('C', 1), ('F', 2)],
        'C': [('A', 3), ('B', 1), ('D', 1), ('E', 5)],
        'D': [('C', 1), ('E', 9), ('F', 3)],
        'E': [('A', 11), ('C', 5), ('D', 9)],
        'F': [('B', 2), ('D', 3)]
    }

    shortest_path(my_graph, 'A', 'F')

if __name__ == '__main__':
    main()
