'''
Implement a solution for a Constraint Satisfaction Problem using Branch and Bound and
Backtracking for n-queens problem or a graph coloring problem.
'''

#Number of queens
print("Enter the number of queens: ")
N = int(input())

#chessboard
#NxN matrix with all elements 0
board = [[0] * N for _ in range(N)]


def is_attack(i, j):
    #checking if there is a queen in row or column
    for k in range(0, N):
        if board[i][k] == 1 or board[k][j] == 1:
            return True
    #checking diagonals
    for k in range(0, N):
        for l in range(0, N):
            if (k + l == i + j) or (k - l == i - j):
                if board[k][l] == 1:
                    return True
    return False


def N_queen(n):
    #if n is 0, solution found
    if n == 0:
        return True
    for i in range(0, N):
        for j in range(0, N):
            if (not (is_attack(i, j))) and (board[i][j] != 1):
                board[i][j] = 1
                #recursion whether we can put the next queen with this arrangment or not
                if N_queen(n - 1) == True:
                    return True
                board[i][j] = 0
    return False


N_queen(N)
print('Board:')
for i in board:
    print(i)





'''

Implement a solution for a Constraint Satisfaction Problem using Branch and Bound and
Backtracking for n-queens problem or a graph coloring problem.

This is the problem statement of the program.

print("Enter the number of queens: ")
Prints message to enter number of queens.

N = int(input())
Takes number of queens as input.

board = [[0] * N for _ in range(N)]
Creates NxN chessboard matrix.

All elements are initially 0.

0 means empty space.

1 means queen is placed.

Example for N = 4:
[
[0,0,0,0],
[0,0,0,0],
[0,0,0,0],
[0,0,0,0]
]

def is_attack(i, j):
Creates function to check whether queen can attack position (i,j).

i is row number.

j is column number.

for k in range(0, N):
Loop checks all rows and columns.

if board[i][k] == 1 or board[k][j] == 1:
Checks whether queen already exists in same row or same column.

return True
Returns True if attack is possible.

for k in range(0, N):
Loop checks diagonals.

for l in range(0, N):
Checks every board position.

if (k + l == i + j) or (k - l == i - j):
Checks both diagonals.

(k + l == i + j)
Checks left diagonal.

(k - l == i - j)
Checks right diagonal.

if board[k][l] == 1:
Checks whether queen exists on diagonal.

return True
Returns True if attack found.

return False
Returns False if position is safe.

def N_queen(n):
Creates recursive function to solve N-Queen problem.

n represents number of queens remaining to place.

if n == 0:
Checks whether all queens are placed successfully.

return True
Returns True because solution is found.

for i in range(0, N):
Loop checks all rows.

for j in range(0, N):
Loop checks all columns.

if (not (is_attack(i, j))) and (board[i][j] != 1):
Checks whether current position is safe and empty.

board[i][j] = 1
Places queen on board.

if N_queen(n - 1) == True:
Recursive call to place next queen.

Backtracking checks whether remaining queens can be placed.

return True
Returns True if complete solution found.

board[i][j] = 0
Removes queen if solution not possible.

This step is called Backtracking.

Backtracking means undoing previous step and trying another possibility.

return False
Returns False if no valid position found.

N_queen(N)
Calls N-Queen function.

Starts placing N queens on board.

print('Board:')
Prints board heading.

for i in board:
Loop prints each row of chessboard.

print(i)
Prints current row.

Constraint Satisfaction Problem means solving problem under given rules or constraints.

In N-Queen problem constraints are:
1. No two queens in same row.
2. No two queens in same column.
3. No two queens in same diagonal.

Branch means trying one possible choice.

Bound means checking constraints before continuing.

Backtracking means removing wrong choice and trying another path.

The algorithm uses recursion and backtracking to find valid arrangement.

Example Output for N = 4:

Board:
[0, 1, 0, 0]
[0, 0, 0, 1]
[1, 0, 0, 0]
[0, 0, 1, 0]

Here no queens attack each other.
'''    