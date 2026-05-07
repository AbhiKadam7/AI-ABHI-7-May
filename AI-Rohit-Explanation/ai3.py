'''
Implement Greedy search algorithm for any of the following application:
I. Selection Sort
II. Minimum Spanning Tree
III. Single-Source Shortest Path Problem
IV. Job Scheduling Problem
V. Prim's Minimal Spanning Tree Algorithm
VI. Kruskal's Minimal Spanning Tree Algorithm
VII. Dijkstra's Minimal Spanning Tree Algorithm
'''


def prim(adjacency_list):
    n = len(adjacency_list)
    visited = [False] * n
    mst_weight = 0
    mst_edges = []

    def find_min_edge():
        min_weight = 9999
        min_edge = None
        for i in range(n):
            if visited[i]:
                for j, weight in adjacency_list[i].items():
                    if not visited[j] and weight < min_weight:
                        min_weight = weight
                        min_edge = (i, j, weight)
        return min_edge

    visited[0] = True
    for i in range(n - 1):
        min_edge = find_min_edge()
        if min_edge is None:
            break
        mst_edges.append(min_edge)
        mst_weight += min_edge[2]
        visited[min_edge[1]] = True
    print("MST Weight: ", mst_weight)
    print("MST Edges:\n", mst_edges)


adjacency_list = [
    {1: 2, 3: 6},
    {0: 2, 2: 3, 3: 8, 4: 5},
    {1: 3, 4: 7},
    {0: 6, 1: 8, 4: 9},
    {1: 5, 2: 7, 3: 9}
]

if __name__ == '__main__':
    prim(adjacency_list)





'''
Implement Greedy search algorithm for any of the following application:
I. Selection Sort
II. Minimum Spanning Tree
III. Single-Source Shortest Path Problem
IV. Job Scheduling Problem
V. Prim's Minimal Spanning Tree Algorithm
VI. Kruskal's Minimal Spanning Tree Algorithm
VII. Dijkstra's Minimal Spanning Tree Algorithm

This is the problem statement of the program.

def prim(adjacency_list):
Creates Prim’s Algorithm function.

adjacency_list stores graph connections and edge weights.

n = len(adjacency_list)
Finds total number of vertices in graph.

visited = [False] * n
Creates visited list and initially marks all vertices as False.

False means node is not visited.

mst_weight = 0
Stores total weight of Minimum Spanning Tree.

mst_edges = []
Stores edges selected in Minimum Spanning Tree.

def find_min_edge():
Creates function to find minimum weight edge.

min_weight = 9999
Stores minimum edge weight initially as very large number.

min_edge = None
Stores minimum edge information.

for i in range(n):
Loop checks all vertices.

if visited[i]:
Checks whether current node is visited.

for j, weight in adjacency_list[i].items():
Gets neighbour node and edge weight.

j is neighbour vertex.

weight is edge cost.

if not visited[j] and weight < min_weight:
Checks whether neighbour is unvisited and edge weight is smaller.

min_weight = weight
Updates minimum edge weight.

min_edge = (i, j, weight)
Stores minimum edge information.

return min_edge
Returns smallest edge found.

visited[0] = True
Marks first node as visited.

for i in range(n - 1):
Loop runs n-1 times because MST contains n-1 edges.

min_edge = find_min_edge()
Finds minimum weight edge.

if min_edge is None:
Checks whether no edge found.

break
Stops loop if graph is disconnected.

mst_edges.append(min_edge)
Adds selected edge into MST.

mst_weight += min_edge[2]
Adds edge weight into total MST weight.

min_edge[2] means edge weight.

visited[min_edge[1]] = True
Marks destination vertex as visited.

print("MST Weight: ", mst_weight)
Prints total weight of Minimum Spanning Tree.

print("MST Edges:\n", mst_edges)
Prints all selected MST edges.

adjacency_list = [
Creates graph using adjacency list representation.

{1: 2, 3: 6}
Vertex 0 is connected to vertex 1 with weight 2 and vertex 3 with weight 6.

{0: 2, 2: 3, 3: 8, 4: 5}
Vertex 1 is connected to 0, 2, 3 and 4.

{1: 3, 4: 7}
Vertex 2 is connected to 1 and 4.

{0: 6, 1: 8, 4: 9}
Vertex 3 is connected to 0, 1 and 4.

{1: 5, 2: 7, 3: 9}
Vertex 4 is connected to 1, 2 and 3.

]
Ends adjacency list.

if __name__ == '__main__':
Checks whether file is executed directly.

prim(adjacency_list)
Calls Prim’s Algorithm function.

Prim’s Algorithm finds Minimum Spanning Tree using greedy approach.

Greedy approach means selecting smallest possible edge at every step.

Minimum Spanning Tree connects all vertices with minimum total cost.

MST does not contain cycles.

Final Output:
MST Weight: 16

MST Edges:
[(0, 1, 2), (1, 2, 3), (1, 4, 5), (0, 3, 6)]
    '''