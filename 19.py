'''
19)There are flight paths between cities. If there is a flight between city A and city B then 
there is an edge between the cities. The cost of the edge can be the time that flight takes 
to reach city B from A, or the amount of fuel used for the journey. Represent this as a 
graph. The node can be represented by airport name or name of the city. Use 
adjacency matrix representation of the graph. Check whether the graph is connected 
or not. Justify the storage representation used.
'''
# Create graph using adjacency matrix
n = int(input("Enter number of cities: "))
cities = []
for i in range(n):
    city = input(f"Enter name of city {i+1}: ")
    cities.append(city)

graph = [[0]*n for _ in range(n)]

# Take input for flight paths (edges)
print("\nEnter flight connections (cost > 0 if flight exists, 0 if none):")
for i in range(n):
    for j in range(n):
        if i != j:
            graph[i][j] = int(input(f"Cost from {cities[i]} to {cities[j]}: "))
        else:
            graph[i][j] = 0

# Display adjacency matrix
print("\nAdjacency Matrix:")
for row in graph:
    print(row)

# Check connectivity using DFS
visited = [False]*n

def dfs(v):
    visited[v] = True
    for i in range(n):
        if graph[v][i] != 0 and not visited[i]:
            dfs(i)

dfs(0)  # start from first city

if all(visited):
    print("\nGraph is Connected — All cities are reachable.")
else:
    print("\nGraph is NOT Connected — Some cities are not reachable.")
