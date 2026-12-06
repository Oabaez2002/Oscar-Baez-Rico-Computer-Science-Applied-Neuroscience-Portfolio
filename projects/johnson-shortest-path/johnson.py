# Oscar A. Baez Rico — CCOM 4006, May 2024
# Original coursework logic; comments and blank lines condensed for publication.
import math
def load_data(fileName):
    G = {}
    V = 0
    E = 0
    with open(fileName) as file:
        V, E = map(int, file.readline().strip().split())
        for _ in range(E):
            node1, node2, weight = map(int, file.readline().strip().split())
            G.setdefault(node1, []).append((node2, weight))
    return G
def dijkstra(G, s):
    X = set()
    results = {vertex: math.inf for vertex in G}
    results[s] = 0
    while len(X) < len(G):
        min_d = math.inf
        min_vertex = None
        for v in G:
            if v not in X and results[v] < min_d:
                min_d = results[v]
                min_vertex = v
        if min_vertex is None:
            break
        for neighbor, weight in G[min_vertex]:
            if neighbor not in X:
                new_dist = results[min_vertex] + weight
                if new_dist < results[neighbor]:
                    results[neighbor] = new_dist
        X.add(min_vertex)
    return results
def bellman_ford(G, s):
    n = len(G)
    vertices = list(G.keys())
    A = {v: math.inf for v in vertices}
    A[s] = 0
    for _ in range(n - 1):
        for u in G:
            for v, weight in G[u]:
                if A[u] != math.inf and A[u] + weight < A[v]:
                    A[v] = A[u] + weight
    for u in G:
        for v, weight in G[u]:
            if A[u] != math.inf and A[u] + weight < A[v]:
                return None
    return A
def johnson(G):
    new_vertex = max(G.keys()) + 1
    G[new_vertex] = [(v, 0) for v in G]
    h = bellman_ford(G, new_vertex)
    if h is None:
        return "The graph has a negative cycle!"
    del G[new_vertex]
    G_adjusted = {u: [(v, weight + h[u] - h[v]) for v, weight in G[u]] for u in G}
    d = {u: dijkstra(G_adjusted, u) for u in G_adjusted}
    for u in d:
        for v in d[u]:
            d[u][v] -= h[u] - h[v]
    return d
try:
    G = load_data("johnson_test1.txt")
    edges = johnson(G)
    if isinstance(edges, str):
        print(edges)
    else:
        for u in edges:
            for v in edges[u]:
                if edges[u][v] != math.inf:
                    print(f"d({u},{v}) = {edges[u][v]}")
                else:
                    print(f"d({u},{v}) = undefined")
except FileNotFoundError:
    print("ERROR: File not found")
