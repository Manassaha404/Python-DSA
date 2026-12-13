# Adjacency List 
# Each node maps to a list of its neighbors. It uses little memory and is fast for sparse graphs. 




from collections import defaultdict

# Undirected graph
graph = defaultdict(list)

def add_edge(u, v):
    graph[u].append(v)
    graph[v].append(u)  # remove this line for a directed graph

add_edge(0, 1)
add_edge(0, 2)
add_edge(1, 3)
add_edge(2, 3)

print(dict(graph))
# {0: [1, 2], 1: [0, 3], 2: [0, 3], 3: [1, 2]}



