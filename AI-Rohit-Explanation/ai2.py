'''
Implement A star Algorithm for any game search problem.
'''


def aStarAlgo(start_node, stop_node):
    open_set = set(start_node)
    closed_set = set()
    g = {}  #store distance from starting node
    parents = {}  # parents contains an adjacency map of all nodes
    #distance of starting node from itself is zero
    g[start_node] = 0
    #start_node is root node i.e it has no parent nodes
    #so start_node is set to its own parent node
    parents[start_node] = start_node
    while len(open_set) > 0:
        n = None
        #node with lowest f() is found
        for v in open_set:
            if n == None or g[v] + heuristic(v) < g[n] + heuristic(n):
                n = v
        if n == stop_node or Graph_nodes[n] == None:
            pass
        else:
            for (m, weight) in get_neighbors(n):
                #nodes 'm' not in first and last set are added to first
                #n is set its parent
                if m not in open_set and m not in closed_set:
                    open_set.add(m)
                    parents[m] = n
                    g[m] = g[n] + weight
                #for each node m,compare its distance from start i.e g(m) to the
                #from start through n node
                else:
                    if g[m] > g[n] + weight:
                        #update g(m)
                        g[m] = g[n] + weight
                        #change parent of m to n
                        parents[m] = n
                        #if m in closed set,remove and add to open
                        if m in closed_set:
                            closed_set.remove(m)
                            open_set.add(m)
        if n == None:
            print('Path does not exist!')
            return None

        # if the current node is the stop_node
        # then we begin reconstructin the path from it to the start_node
        if n == stop_node:
            path = []
            while parents[n] != n:
                path.append(n)
                n = parents[n]
            path.append(start_node)
            path.reverse()
            print('Path found: {}'.format(path))
            return path
        # remove n from the open_list, and add it to closed_list
        # because all of his neighbors were inspected
        open_set.remove(n)
        closed_set.add(n)
    print('Path does not exist!')
    return None


#define fuction to return neighbor and its distance
#from the passed node
def get_neighbors(v):
    if v in Graph_nodes:
        return Graph_nodes[v]
    else:
        return None


#for simplicity we ll consider heuristic distances given
#and this function returns heuristic distance for all nodes
def heuristic(n):
    H_dist = {
        'A': 11,
        'B': 6,
        'C': 5,
        'D': 7,
        'E': 3,
        'F': 6,
        'G': 5,
        'H': 3,
        'I': 1,
        'J': 0
    }
    return H_dist[n]


#Describe your graph here
Graph_nodes = {
    'A': [('B', 6), ('F', 3)],
    'B': [('A', 6), ('C', 3), ('D', 2)],
    'C': [('B', 3), ('D', 1), ('E', 5)],
    'D': [('B', 2), ('C', 1), ('E', 8)],
    'E': [('C', 5), ('D', 8), ('I', 5), ('J', 5)],
    'F': [('A', 3), ('G', 1), ('H', 7)],
    'G': [('F', 1), ('I', 3)],
    'H': [('F', 7), ('I', 2)],
    'I': [('E', 5), ('G', 3), ('H', 2), ('J', 3)],
}

aStarAlgo('A', 'J')





'''
Implement A star Algorithm for any game search problem.

This is the problem statement of the program.

def aStarAlgo(start_node, stop_node):
This creates A* Algorithm function.

start_node is the starting point.

stop_node is the destination node.

open_set = set(start_node)
Creates open set to store nodes that need to be checked.

closed_set = set()
Creates closed set to store already visited nodes.

g = {}
Stores actual distance from starting node.

parents = {}
Stores parent of each node.

g[start_node] = 0
Distance from start node to itself is 0.

parents[start_node] = start_node
Start node is parent of itself.

while len(open_set) > 0:
Loop runs until open_set becomes empty.

n = None
Stores current best node.

for v in open_set:
Checks all nodes present in open_set.

if n == None or g[v] + heuristic(v) < g[n] + heuristic(n):
Finds node with minimum f(n) value.

f(n) = g(n) + h(n)
A* formula used to find best path.

g(v) is actual distance from start node.

heuristic(v) is estimated distance to goal node.

n = v
Stores node having smallest f(n).

if n == stop_node or Graph_nodes[n] == None:
Checks whether goal node is reached.

pass
Do nothing and continue.

else:
If goal node not reached, check neighbours.

for (m, weight) in get_neighbors(n):
Gets neighbour node and edge cost.

m is neighbour node.

weight is edge distance between nodes.

if m not in open_set and m not in closed_set:
Checks whether neighbour is new node.

open_set.add(m)
Adds neighbour into open_set.

parents[m] = n
Stores current node as parent of neighbour.

g[m] = g[n] + weight
Calculates distance from start node to neighbour.

else:
If node already exists, check for better path.

if g[m] > g[n] + weight:
Checks whether new path is shorter.

g[m] = g[n] + weight
Updates shorter distance value.

parents[m] = n
Changes parent to better path node.

if m in closed_set:
Checks whether node already visited.

closed_set.remove(m)
Removes node from closed_set.

open_set.add(m)
Adds node again into open_set for rechecking.

if n == None:
Checks whether no valid node found.

print('Path does not exist!')
Prints path not found message.

return None
Stops function execution.

if n == stop_node:
Checks whether destination node reached.

path = []
Creates empty list to store final path.

while parents[n] != n:
Backtracks from destination to start node.

path.append(n)
Adds current node into path.

n = parents[n]
Moves to parent node.

path.append(start_node)
Adds starting node into path.

path.reverse()
Reverses path because path was created backward.

print('Path found: {}'.format(path))
Prints final shortest path.

return path
Returns shortest path.

open_set.remove(n)
Removes current node from open_set.

closed_set.add(n)
Adds current node into closed_set.

print('Path does not exist!')
Prints message if path not found.

return None
Stops function.

def get_neighbors(v):
Creates function to return neighbours of node.

if v in Graph_nodes:
Checks whether node exists in graph.

return Graph_nodes[v]
Returns neighbours of node.

else:
If node not present in graph.

return None
Returns nothing.

def heuristic(n):
Creates heuristic function.

H_dist = {
Stores heuristic values of all nodes.

'A': 11
Estimated distance from A to goal is 11.

'B': 6
Estimated distance from B to goal is 6.

'C': 5
Estimated distance from C to goal is 5.

'D': 7
Estimated distance from D to goal is 7.

'E': 3
Estimated distance from E to goal is 3.

'F': 6
Estimated distance from F to goal is 6.

'G': 5
Estimated distance from G to goal is 5.

'H': 3
Estimated distance from H to goal is 3.

'I': 1
Estimated distance from I to goal is 1.

'J': 0
Estimated distance from J to goal is 0 because J is goal node.

}
Ends heuristic dictionary.

return H_dist[n]
Returns heuristic value of node.

Graph_nodes = {
Creates graph dictionary.

'A': [('B', 6), ('F', 3)]
A is connected to B with cost 6 and F with cost 3.

'B': [('A', 6), ('C', 3), ('D', 2)]
B is connected to A, C and D.

'C': [('B', 3), ('D', 1), ('E', 5)]
C is connected to B, D and E.

'D': [('B', 2), ('C', 1), ('E', 8)]
D is connected to B, C and E.

'E': [('C', 5), ('D', 8), ('I', 5), ('J', 5)]
E is connected to C, D, I and J.

'F': [('A', 3), ('G', 1), ('H', 7)]
F is connected to A, G and H.

'G': [('F', 1), ('I', 3)]
G is connected to F and I.

'H': [('F', 7), ('I', 2)]
H is connected to F and I.

'I': [('E', 5), ('G', 3), ('H', 2), ('J', 3)]
I is connected to E, G, H and J.

}
Ends graph dictionary.

aStarAlgo('A', 'J')
Calls A* Algorithm from A to J.

A is start node.

J is goal node.

Final shortest path found by algorithm:
A → F → G → I → J



'''