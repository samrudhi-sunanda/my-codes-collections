'''
15)A pizza shop receives multiple orders from several locations. Assume that one pizza boy 
is tasked with delivering pizzas in nearby locations, which is represented using a graph. 
The time required to reach from one location to another represents node connections. 
Solve the problem of delivering a pizza to all customers in the minimum time. Use 
appropriate data structures.
'''
# Pizza Delivery Problem using Prim's Algorithm (MST)

INF = 999999
# Time between locations (graph as adjacency matrix)
# 0 means same place, INF means no direct path
graph = [
    [0, 4, 3, INF],
    [4, 0, 1, 2],
    [3, 1, 0, 4],
    [INF, 2, 4, 0]
]

n = len(graph)
visited = [False] * n
visited[0] = True   # Start from first location
total_time = 0

for _ in range(n - 1):
    min_edge = INF
    a = b = 0
    for i in range(n):
        if visited[i]:
            for j in range(n):
                if not visited[j] and 0 < graph[i][j] < min_edge:
                    min_edge = graph[i][j]
                    a, b = i, j
    visited[b] = True
    total_time += min_edge
    print(f"Connect Location {a} -> {b} (Time {min_edge})")

print("\nMinimum total time to deliver pizzas:", total_time)
