from collections import deque

class Graph:
    def __init__(self, directed=False):
        self.adj = {}
        self.directed = directed

    def add_vertex(self, v):
        self.adj.setdefault(v, [])

    def add_edge(self, u, v):
        self.add_vertex(u); self.add_vertex(v)
        self.adj[u].append(v)
        if not self.directed:
            self.adj[v].append(u)

    def bfs(self, start):
        visited = {start}
        queue = deque([start])
        order = []
        while queue:
            v = queue.popleft()
            order.append(v)
            for n in self.adj[v]:
                if n not in visited:
                    visited.add(n)
                    queue.append(n)
        return order

    def dfs_iterative(self, start):
        visited, stack, order = set(), [start], []
        while stack:
            v = stack.pop()
            if v in visited:
                continue
            visited.add(v)
            order.append(v)
            for n in reversed(self.adj[v]):
                if n not in visited:
                    stack.append(n)
        return order

    def dfs_recursive(self, start):
        visited, order = set(), []
        def visit(v):
            visited.add(v)
            order.append(v)
            for n in self.adj[v]:
                if n not in visited:
                    visit(n)
        visit(start)
        return order
    
    
g = Graph()
for u, v in [("A","B"),("A","C"),("B","D"),("B","E"),("C","F"),("E","F"),("D","G")]:
    g.add_edge(u, v)

print("BFS from A:             ", " -> ".join(g.bfs("A")))
print("DFS (iterative) from A: ", " -> ".join(g.dfs_iterative("A")))
print("DFS (recursive) from A: ", " -> ".join(g.dfs_recursive("A")))