def BubbleSort(maze):

    holder = 0
    for i in range(len(maze)):
        for i in range(len(maze)):
            if i + 1 <= len(maze) - 1:
                if maze[i] > maze[i + 1]:
                    holder = maze[i]
                    maze[i] = maze[i + 1]
                    maze[i + 1] = holder
                    
    print(maze)

def InsertionSort(maze):
    holder = 0
    for i in range(len(maze)):
        if i + 1 <= len(maze) - 1:
            if maze[i + 1] < maze[i]:
                holder = maze[i]
                maze[i] = maze[i + 1]
                maze[i + 1] = holder
                while i > 0: 
                    if maze[i] < maze[i - 1]:
                        holder = maze[i]
                        maze[i] = maze[i - 1]
                        maze[i - 1] = holder
                    i -= 1
            print(maze)

def SelectionSort(maze):
    min = 0 
    holder = 0
    for e in range(len(maze) - 1):
        for i in range(e + 1, len(maze)):
            if maze[min] > maze[i]:
                min = i
        holder = maze[e]
        maze[e] = maze[min]
        maze[min] = holder
        print(maze)

def SelectionSort2(maze):
    for e in range(len(maze) - 1):
        # Assume the minimum is at the current index
        min_index = e
        # Find the index of the minimum element in the remaining unsorted part
        for i in range(e + 1, len(maze)):
            if maze[i] < maze[min_index]:
                min_index = i

        # Swap the found minimum element with the element at index e
        maze[e], maze[min_index] = maze[min_index], maze[e]
        print(maze)
        # Print the list after each pass
        # print(maze)

# Takes user input and finds maximum possible exponent under the threshold value the user provides
def FindMaxExpWithRecursion(x, threshold, y, exp):
    if y >= threshold:
        return exp - 2 # (y, exp)
    y = x**exp
    return FindMaxExpWithRecursion(x, threshold, y, exp + 1)

def FindExpWithRecursion(x, y, exp):
    result = 0
    if exp >= y:
        return exp # (y, exp)
    result = x**exp
    exp += 1
    print(exp)
    return FindExpWithRecursion(x, y, exp)

            
# def PrintMaze(maze):
#     str_col = ""
#     for row in range(len(maze)):
#         for col in range(len(maze[row])):
#             str_col += str(maze[row][col]) + " "
#         print(str_col)
#         str_col = ""

def main():
    # maze = [51, 18, 4, 93, 34, 5, 16, 12, 10, 345, 2390, 3]

    

    # PrintMaze(maze)

    exp = FindMaxExpWithRecursion(int(input('Enter The Base Number: ')), int(input('Enter the Threshold: ')), 0, 0)
    print('Max Exponent: ' + str(exp))


if __name__ == "__main__":
    main()
