
shelf = [
    ["Teddy Bear", "Lego", "Doll"],
    ["Car", "Puzzle", "Blocks"],
    ["Robot", "Action Figure", "Ball"]
]

print(shelf[2][2])

print()
print("-----------------------------------------------")
print()

str_col = ""
for row in range(len(shelf)):  # Loop through each row
    for col in range(len(shelf[row])):  # Loop through each column in the current row
        str_col += "shelf[" + str(row) + "][" + str(col) + "], " 
    print(str_col)
    str_col = ""
    
print()
print("-----------------------------------------------")
print()

str_col = ""
for row in range(len(shelf)):  # Loop through each row
    for col in range(len(shelf[row])):  # Loop through each column in the current row
        str_col +=  shelf[row][col] + " "
    print(str_col)
    str_col = ""   

def SelectionSort(maze):
    min = 0 
    holder = 0
    for e in range(len(maze)):
        i = e
        while i < len(maze):
            if maze[min] > maze[i]:
                min = i
            i += 1
        holder = maze[e]
        maze[e] = maze[min]
        maze[min] = holder
        print(min)
        print(maze)

