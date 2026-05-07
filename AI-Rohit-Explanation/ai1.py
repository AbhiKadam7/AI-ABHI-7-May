'''
Implement depth first search algorithm and Breadth First Search algorithm, Use an undirected
graph and develop a recursive algorithm for searching all the vertices of a graph or tree data
structure.
'''

'''
This program implements two graph traversal algorithms:

DFS (Depth First Search)
BFS (Breadth First Search)

Both are used to visit all nodes (vertices) in a graph.

I will explain the entire code in very simple language step-by-step.

1. What is a Graph?

A graph is made of:

Nodes (Vertices) → like points
Edges → connections between nodes

2. DFS vs BFS
DFS (Depth First Search)
Goes deep first
Uses recursion or stack
Example path:

BFS (Breadth First Search)
Visits level by level
Uses queue
'''


def dfs(visited, graph, node):#creates dfs function 
     
    '''
    Parameters:
    visited → stores already visited nodes
    graph → graph dictionary
    node → current node
    '''
    if node not in visited: # check that if we already visit the node , if not continue dfs , if already - stop(avoids infinite loop)
        print(node, end=" ")#Print current node.  - print in same line with space
        visited.add(node) #Adds node into visited set.   - This prevents revisiting same node.
        for neighbour in graph[node]:#VISIT ALL NEIGHBOURS ,Gets all connected nodes.
            dfs(visited, graph, neighbour) #RECURSIVE CALL , Calls DFS again for neighbour. This is recursion


def bfs(visited, graph, node, queue): #this creates bfs function
    visited.add(node) #ADD START NODE
    queue.append(node)
    '''
    Parameters:

    visited → visited nodes
    graph → graph dictionary
    node → starting node
    queue → queue for BFS
    
    '''

    while queue: #Runs until queue becomes empty. , “Keep working while queue has nodes.”
        s = queue.pop(0) #Removes first node from queue.  , FIFO (First In First Out)
        print(s, end=" ") #Print current node.
        for neighbour in graph[s]:#CHECK NEIGHBOURS ,Gets neighbours of current node.
            if neighbour not in visited:#IF NOT VISITED Avoids revisiting nodes.
                visited.add(neighbour)#ADD TO VISITED AND QUEUE
                queue.append(neighbour)


def main():#Main function starts execution.
    visited1 = set()  # TO keep track of DFS visited nodes
    visited2 = set()  # TO keep track of BFS visited nodes
    '''
    CREATE VISITED SETS 
    Two sets:
    one for DFS
    one for BFS
    Because both algorithms work separately.
    '''
    queue = []  # CREATE QUEUE For BFS
    n = int(input("Enter number of nodes : ")) #INPUT NUMBER OF NODES ,User enters total nodes.
    graph = dict()#CREATE EMPTY GRAPH ,Creates dictionary.#graph{}

    for i in range(1, n + 1):#TAKE GRAPH INPUT #run loop from 1 to n
        edges = int(input("Enter number of edges for node {} : ".format(i))) #NUMBER OF EDGES ,ask - “How many neighbours for this node?”
        graph[i] = list() #CREATE EMPTY LIST
        for j in range(1, edges + 1):
            node = int(input("Enter edge {} for node {} : ".format(j, i)))
            graph[i].append(node)

    print("DFS: ", end="")
    dfs(visited1, graph, 1)
    print()
    print("BFS: ", end="")
    bfs(visited2, graph, 1, queue)


if __name__ == "__main__":
    main()

    # graph = {
    #     '1' : ['2','3'],
    #     '2' : ['4', '5'],
    #     '3' : ['6','7'],
    #     '4' : [],
    #     '5' : [],
    #     '6' : [],
    #     '7' : []
    #     DFS : 1 2 4 5 3 6 7 
    #     BFS : 1 2 3 4 5 6 7 
    # }






    '''
    This program implements two graph traversal algorithms:
1. DFS (Depth First Search)
2. BFS (Breadth First Search)

Both are used to visit all nodes (vertices) in a graph.

A graph is made of Nodes (Vertices) and Edges (connections between nodes).

DFS (Depth First Search) goes deep first and uses recursion or stack.

BFS (Breadth First Search) visits level by level and uses queue.

def dfs(visited, graph, node):
This creates DFS function.

visited stores already visited nodes.

graph stores the complete graph structure.

node is the current node.

if node not in visited:
Checks whether node is already visited or not.

print(node, end=" ")
Prints current node.

visited.add(node)
Adds node into visited set.

for neighbour in graph[node]:
Gets all neighbours connected to current node.

dfs(visited, graph, neighbour)
Function calls itself recursively for neighbour node.

DFS keeps going deeper until no neighbour is left.

def bfs(visited, graph, node, queue):
This creates BFS function.

queue is used in BFS for storing nodes level by level.

visited.add(node)
Marks start node as visited.

queue.append(node)
Adds start node into queue.

while queue:
Loop runs until queue becomes empty.

s = queue.pop(0)
Removes first element from queue.

Queue follows FIFO (First In First Out).

print(s, end=" ")
Prints current node.

for neighbour in graph[s]:
Gets all neighbours of current node.

if neighbour not in visited:
Checks whether neighbour is already visited or not.

visited.add(neighbour)
Marks neighbour as visited.

queue.append(neighbour)
Adds neighbour into queue.

BFS visits nodes level by level.

def main():
Main function starts program execution.

visited1 = set()
Creates visited set for DFS.

visited2 = set()
Creates visited set for BFS.

queue = []
Creates empty queue for BFS.

n = int(input("Enter number of nodes : "))
Takes total number of nodes as input.

graph = dict()
Creates empty graph dictionary.

for i in range(1, n + 1):
Loop runs for all nodes.

edges = int(input(...))
Takes number of edges for current node.

graph[i] = list()
Creates empty neighbour list for node.

for j in range(1, edges + 1):
Loop runs for all neighbour edges.

node = int(input(...))
Takes neighbour node input.

graph[i].append(node)
Adds neighbour into graph.

print("DFS: ", end="")
Prints DFS heading.

dfs(visited1, graph, 1)
Starts DFS traversal from node 1.

print("BFS: ", end="")
Prints BFS heading.

bfs(visited2, graph, 1, queue)
Starts BFS traversal from node 1.

if __name__ == "__main__":
Checks whether file is executed directly.

main()
Calls main function.

set() stores unique values only.

visited set prevents infinite loops.

Recursion means function calling itself.

DFS uses recursion to go deeper into graph.

BFS uses queue to visit nodes level by level.

DFS output for sample graph:
1 2 4 5 3 6 7

BFS output for sample graph:
1 2 3 4 5 6 7

DFS goes deep first.

BFS visits nearest nodes first.

Complete program flow:
Take input → Create graph → Run DFS → Run BFS → Print outputs.
    
    '''