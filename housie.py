"""
QUESTION:
A haunted house is represented as a grid of numbers where each cell contains either:
- A positive integer (representing treasure/energy gained), or
- A negative integer (representing a ghost draining energy).

A person starts at the top-left corner (0,0) and wants to escape from the bottom-right corner.
They can only move either RIGHT or DOWN at each step.

Task:
1. Write a Python program to calculate the maximum sum (energy) the person can collect while escaping.
2. Also display the path taken that gives this maximum sum.
3. Demonstrate the solution with a sample haunted house grid.

This problem is inspired by path-finding in a haunted house, designed independently without AI or external code.
"""

def find_max_energy_path(house):
    rows, cols = len(house), len(house[0])
    
    # DP table for max sum
    dp = [[0] * cols for _ in range(rows)]
    # To track path
    path_tracker = [[None] * cols for _ in range(rows)]
    
    dp[0][0] = house[0][0]
    
    # Fill first row
    for j in range(1, cols):
        dp[0][j] = dp[0][j-1] + house[0][j]
        path_tracker[0][j] = (0, j-1)
    
    # Fill first column
    for i in range(1, rows):
        dp[i][0] = dp[i-1][0] + house[i][0]
        path_tracker[i][0] = (i-1, 0)
    
    # Fill rest of the table
    for i in range(1, rows):
        for j in range(1, cols):
            if dp[i-1][j] > dp[i][j-1]:
                dp[i][j] = dp[i-1][j] + house[i][j]
                path_tracker[i][j] = (i-1, j)
            else:
                dp[i][j] = dp[i][j-1] + house[i][j]
                path_tracker[i][j] = (i, j-1)
    
    # Reconstruct path
    path = []
    i, j = rows-1, cols-1
    while (i, j) != (0, 0):
        path.append((i, j))
        i, j = path_tracker[i][j]
    path.append((0, 0))
    path.reverse()
    
    return dp[rows-1][cols-1], path


# Demonstration
if __name__ == "__main__":
    haunted_house = [
        [5, -2, 3],
        [1, -10, 20],
        [4,  2, -1]
    ]
    
    max_sum, path = find_max_energy_path(haunted_house)
    print("Maximum Energy Collected:", max_sum)
    print("Path Taken:", path)
