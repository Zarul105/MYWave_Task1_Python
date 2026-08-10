def find_node_path(graph, start, end):
    if start not in graph or end not in graph:
        return False, []

    if start == end:
        return True, [start]

    queue = [start]
    parents = {start: None}

    while queue:
        current = queue.pop(0)

        if current == end:
            path = []
            while current is not None:
                path.append(current)
                current = parents[current]
            return True, path[::-1]

        for neighbor in graph.get(current, []):
            if neighbor not in parents:
                parents[neighbor] = current
                queue.append(neighbor)

    return False, []