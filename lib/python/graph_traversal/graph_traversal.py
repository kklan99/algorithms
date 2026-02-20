"""
Graph traversal algorithms: BFS, DFS, and Iterative Deepening DFS.

Operates on a directed graph represented as an adjacency list. The Graph
class supports both directed and undirected edges and provides three
traversal strategies that each return vertices in the order visited.
"""

from collections import deque


class Graph:
    """Directed graph backed by an adjacency list (dict of lists)."""

    def __init__(self):
        self.adj = {}

    def add_vertex(self, v):
        if v not in self.adj:
            self.adj[v] = []

    def add_edge(self, u, v):
        """Add a directed edge from u to v."""
        self.add_vertex(u)
        self.add_vertex(v)
        self.adj[u].append(v)

    def add_undirected_edge(self, u, v):
        self.add_edge(u, v)
        self.add_edge(v, u)

    def neighbors(self, v):
        return self.adj.get(v, [])

    def vertices(self):
        return list(self.adj.keys())

    # ------------------------------------------------------------------
    # Breadth-First Search
    # ------------------------------------------------------------------

    def bfs(self, start):
        """
        Traverse the graph in breadth-first order starting from *start*.
        Returns a list of vertices in the order they were first visited.

        Time:  O(V + E)
        Space: O(V)
        """
        visited = set()
        order = []
        queue = deque([start])
        visited.add(start)

        while queue:
            v = queue.popleft()
            order.append(v)
            for neighbor in self.neighbors(v):
                if neighbor not in visited:
                    visited.add(neighbor)
                    queue.append(neighbor)

        return order

    # ------------------------------------------------------------------
    # Depth-First Search (iterative)
    # ------------------------------------------------------------------

    def dfs(self, start):
        """
        Traverse the graph in depth-first order starting from *start*
        using an explicit stack (iterative).
        Returns a list of vertices in the order they were first visited.

        Time:  O(V + E)
        Space: O(V)
        """
        visited = set()
        order = []
        stack = [start]

        while stack:
            v = stack.pop()
            if v in visited:
                continue
            visited.add(v)
            order.append(v)
            for neighbor in reversed(self.neighbors(v)):
                if neighbor not in visited:
                    stack.append(neighbor)

        return order

    # ------------------------------------------------------------------
    # Depth-First Search (recursive)
    # ------------------------------------------------------------------

    def dfs_recursive(self, start):
        """
        Traverse the graph in depth-first order starting from *start*
        using recursion.
        Returns a list of vertices in the order they were first visited.

        Time:  O(V + E)
        Space: O(V)  (call stack)
        """
        visited = set()
        order = []
        self._dfs_helper(start, visited, order)
        return order

    def _dfs_helper(self, v, visited, order):
        visited.add(v)
        order.append(v)
        for neighbor in self.neighbors(v):
            if neighbor not in visited:
                self._dfs_helper(neighbor, visited, order)

    # ------------------------------------------------------------------
    # Iterative Deepening Depth-First Search (IDDFS)
    # ------------------------------------------------------------------

    def iddfs(self, start, target):
        """
        Iterative deepening DFS — combines the space efficiency of DFS
        with the completeness (shortest-path guarantee on unweighted
        graphs) of BFS.

        Returns the depth at which *target* is found, or -1 if the target
        is unreachable from *start*.

        Time:  O(V + E)  (amortized across depth iterations)
        Space: O(V)      (depth of the deepest path)
        """
        num_vertices = len(self.adj)
        for depth_limit in range(num_vertices):
            found, _ = self._dls(start, target, depth_limit)
            if found:
                return depth_limit
        return -1

    def _dls(self, node, target, limit):
        """Depth-limited search helper. Returns (found, remaining)."""
        if node == target:
            return True, True
        if limit <= 0:
            return False, True
        any_remaining = False
        for neighbor in self.neighbors(node):
            found, remaining = self._dls(neighbor, target, limit - 1)
            if found:
                return True, True
            if remaining:
                any_remaining = True
        return False, any_remaining


# ------------------------------------------------------------------
# Tests
# ------------------------------------------------------------------

def test():
    # Build a simple directed graph:
    #
    #   0 -> 1 -> 3
    #   |         ^
    #   v         |
    #   2 --------+
    #   |
    #   v
    #   4
    #
    g = Graph()
    g.add_edge(0, 1)
    g.add_edge(0, 2)
    g.add_edge(1, 3)
    g.add_edge(2, 3)
    g.add_edge(2, 4)

    # BFS from 0 visits level-by-level
    bfs_order = g.bfs(0)
    assert bfs_order == [0, 1, 2, 3, 4], f"BFS failed: {bfs_order}"

    # DFS (iterative) from 0
    dfs_order = g.dfs(0)
    assert dfs_order == [0, 1, 3, 2, 4], f"DFS iterative failed: {dfs_order}"

    # DFS (recursive) from 0
    dfs_rec_order = g.dfs_recursive(0)
    assert dfs_rec_order == [0, 1, 3, 2, 4], f"DFS recursive failed: {dfs_rec_order}"

    # IDDFS — find target node at known depth
    assert g.iddfs(0, 3) == 2, "IDDFS depth for node 3 should be 2"
    assert g.iddfs(0, 4) == 2, "IDDFS depth for node 4 should be 2"
    assert g.iddfs(0, 0) == 0, "IDDFS depth for start node should be 0"
    assert g.iddfs(3, 0) == -1, "IDDFS should return -1 for unreachable node"

    # ------------------------------------------------------------------
    # Undirected graph
    # ------------------------------------------------------------------
    ug = Graph()
    ug.add_undirected_edge('A', 'B')
    ug.add_undirected_edge('A', 'C')
    ug.add_undirected_edge('B', 'D')
    ug.add_undirected_edge('C', 'D')
    ug.add_undirected_edge('D', 'E')

    bfs_ug = ug.bfs('A')
    assert set(bfs_ug) == {'A', 'B', 'C', 'D', 'E'}, "BFS should visit all vertices"
    assert bfs_ug[0] == 'A', "BFS should start at 'A'"

    dfs_ug = ug.dfs('A')
    assert set(dfs_ug) == {'A', 'B', 'C', 'D', 'E'}, "DFS should visit all vertices"
    assert dfs_ug[0] == 'A', "DFS should start at 'A'"

    # ------------------------------------------------------------------
    # Edge cases
    # ------------------------------------------------------------------

    # Single-node graph
    sg = Graph()
    sg.add_vertex(42)
    assert sg.bfs(42) == [42]
    assert sg.dfs(42) == [42]
    assert sg.dfs_recursive(42) == [42]

    # Disconnected graph — traversal only reaches the connected component
    dg = Graph()
    dg.add_edge(1, 2)
    dg.add_vertex(3)
    assert 3 not in dg.bfs(1), "BFS should not reach disconnected vertex"
    assert 3 not in dg.dfs(1), "DFS should not reach disconnected vertex"

    # Graph with a cycle
    cg = Graph()
    cg.add_edge('x', 'y')
    cg.add_edge('y', 'z')
    cg.add_edge('z', 'x')
    assert cg.bfs('x') == ['x', 'y', 'z'], "BFS should handle cycles"
    assert cg.dfs('x') == ['x', 'y', 'z'], "DFS should handle cycles"

    print("All tests pass!")


if __name__ == '__main__':
    test()
