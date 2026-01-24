from graph import Graph

g = Graph()

print("===== Building Graph =====\n")
g.add_edge(1, 2)
g.add_edge(1, 3)
g.add_edge(2, 4)
g.add_edge(3, 5)
""""
    1
  2   3
  4   5
"""

g.print_graph()

print("\n===== DFS Recursive =====\n")
print(g.dfs_recursive(1))

print("\n===== DFS Iterative =====\n")
print(g.dfs_iterative(1))

print("\n===== BFS =====\n")
print(g.bfs(1))