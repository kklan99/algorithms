"""
Dijkstra's shortest path algorithm. Given a weighted directed graph represented
as an adjacency list and a source vertex, find the shortest path from the source
to every other vertex. Uses a min-heap (priority queue) for O((V + E) log V)
time complexity where V is the number of vertices and E is the number of edges.

Assumes all edge weights are non-negative.
"""

import heapq


def dijkstra(graph, source):
    """
    Returns a dict mapping each vertex to its shortest distance from source,
    and a dict mapping each vertex to its predecessor on the shortest path.

    graph: dict of { vertex: [(neighbor, weight), ...] }
    source: starting vertex
    """
    dist = {v: float('inf') for v in graph}
    prev = {v: None for v in graph}
    dist[source] = 0

    pq = [(0, source)]

    while pq:
        d, u = heapq.heappop(pq)

        if d > dist[u]:
            continue

        for v, w in graph[u]:
            alt = dist[u] + w
            if alt < dist[v]:
                dist[v] = alt
                prev[v] = u
                heapq.heappush(pq, (alt, v))

    return dist, prev


def shortest_path(graph, source, target):
    """
    Returns the shortest path from source to target as a list of vertices,
    along with its total distance. Returns ([], inf) if no path exists.
    """
    dist, prev = dijkstra(graph, source)

    if dist[target] == float('inf'):
        return [], float('inf')

    path = []
    node = target
    while node is not None:
        path.append(node)
        node = prev[node]
    path.reverse()

    return path, dist[target]


def test():
    # Simple diamond graph:
    #       B
    #      / \
    #  A--+   +--D
    #      \ /
    #       C
    graph = {
        'A': [('B', 1), ('C', 4)],
        'B': [('C', 2), ('D', 6)],
        'C': [('D', 3)],
        'D': [],
    }

    dist, prev = dijkstra(graph, 'A')
    assert dist['A'] == 0
    assert dist['B'] == 1
    assert dist['C'] == 3
    assert dist['D'] == 6

    path, d = shortest_path(graph, 'A', 'D')
    assert path == ['A', 'B', 'C', 'D']
    assert d == 6

    # Disconnected vertex
    graph['E'] = []
    dist, _ = dijkstra(graph, 'A')
    assert dist['E'] == float('inf')

    path, d = shortest_path(graph, 'A', 'E')
    assert path == []
    assert d == float('inf')

    # Single node graph
    single = {'X': []}
    dist, prev = dijkstra(single, 'X')
    assert dist['X'] == 0
    assert prev['X'] is None

    # Larger graph with multiple shortest-path options
    #   0 --1-- 1 --1-- 2
    #   |               |
    #   3               1
    #   |               |
    #   3 ------1------ 4
    graph2 = {
        0: [(1, 1), (3, 3)],
        1: [(0, 1), (2, 1)],
        2: [(1, 1), (4, 1)],
        3: [(0, 3), (4, 1)],
        4: [(3, 1), (2, 1)],
    }

    dist, _ = dijkstra(graph2, 0)
    assert dist[0] == 0
    assert dist[1] == 1
    assert dist[2] == 2
    assert dist[3] == 3
    assert dist[4] == 3

    path, d = shortest_path(graph2, 0, 4)
    assert d == 3
    assert path == [0, 1, 2, 4]

    print("All tests pass!")


if __name__ == '__main__':
    test()
