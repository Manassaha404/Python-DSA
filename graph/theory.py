# Graph Theory:
# A graph G = (V, E) is a non-linear data structure consisting of:
# - V (Vertices / Nodes): The entities in the graph.
# - E (Edges): Connections (pairs of vertices) representing relationships.
#
# 1. Types of Graphs:
# - Undirected Graph: Edges have no direction; (u, v) is the same as (v, u).
# - Directed Graph (Digraph): Edges have direction; (u -> v) != (v -> u).
# - Weighted vs Unweighted: Edges carry a cost/weight or have equal weight.
# - Cyclic vs Acyclic: Contains at least one cycle vs contains no cycles.
# - DAG (Directed Acyclic Graph): Directed graph with no cycles (used in scheduling, topological sort).
# - Connected vs Disconnected: Every vertex is reachable from every other vertex vs not.
#   (In directed graphs: Strongly Connected = every pair mutually reachable;
#    Weakly Connected = connected if edge directions are ignored.)
# - Tree: A connected, acyclic undirected graph (V vertices, V - 1 edges).
# - Bipartite Graph: Vertices can be split into two sets with edges only between sets (no odd-length cycles).
# - Complete Graph: Every pair of distinct vertices is connected by an edge (E = V*(V-1)/2 undirected).
#
# 2. Key Terminology:
# - Degree (undirected): Number of edges incident to a vertex.
#   (Sum of degrees = 2 * |E|).
# - In-degree / Out-degree (directed): Number of incoming / outgoing edges of a vertex.
# - Path: A sequence of vertices connected by edges.
# - Simple Path: A path with no repeated vertices.
# - Cycle: A path that starts and ends at the same vertex (with at least one edge).
# - Connected Component: A maximal subgraph in which any two vertices are connected.
#
# 3. Graph Representations:
# - Adjacency Matrix (V x V 2D array):
#   - Space: O(V^2), Edge lookup: O(1), Iterate neighbors: O(V).
#   - Best for dense graphs (E ~ V^2).
# - Adjacency List (dict/array of lists):
#   - Space: O(V + E), Edge lookup: O(degree(V)), Iterate neighbors: O(degree(V)).
#   - Best for sparse graphs (most real-world and DSA problems).
# - Edge List (list of (u, v, weight) tuples):
#   - Space: O(E).
#   - Useful for algorithms like Kruskal's MST and Bellman-Ford.
#
# 4. Core Traversals & Algorithms:
# - BFS (Breadth-First Search): Uses a Queue; O(V + E) time, O(V) space.
#   Finds shortest path in unweighted graphs and explores level by level.
# - DFS (Depth-First Search): Uses Recursion/Stack; O(V + E) time, O(V) space.
#   Used for cycle detection, connected components, and topological sorting.
# - Topological Sort: Linear ordering of vertices in a DAG such that for u -> v, u comes before v.
# - Shortest Path: Dijkstra's (non-negative weights), Bellman-Ford (negative weights), Floyd-Warshall (all-pairs).
# - Minimum Spanning Tree (MST): Kruskal's (Union-Find / DSU) and Prim's.
