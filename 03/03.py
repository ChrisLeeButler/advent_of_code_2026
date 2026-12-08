def detectForrest(payload):
    count = 0 
    grid = []

    def search(r,c, offset):
        nonlocal count
        nonlocal grid
        nonlocal rows
        nonlocal cols
        topRight = [r,c + offset]
        bottomRight = [r + offset, c + offset]
        bottomLeft = [r + offset, c]
        cords = [[r,c],topRight,bottomLeft,bottomRight]
        inBounds = True
        for cord in cords:
            if  not (cord[0] >= 0 and cord[0] < rows and cord[1] >= 0 and cord[1] < cols):
                inBounds = False
        
        if inBounds:
            if grid[r][c] == "#":
                if grid[topRight[0]][topRight[1]] == "#" and grid[bottomRight[0]][bottomRight[1]] == "#" and grid[bottomLeft[0]][bottomLeft[1]] == "#":
                    count += 1
                search(r,c, offset + 1)





    with open(payload) as file:
        grid = [line.rstrip() for line in file]
        if not grid: return 0
        rows = len(grid)
        if rows == 0: return 0
        cols = len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "#":
                    search(r,c,1)

    
    return count
    



payload = "example1.txt"
result = detectForrest(payload)
print(" testing one: ",result)
payload = "example2.txt"
result = detectForrest(payload)
print(" testing two: ",result)
payload = "example3.txt"
result = detectForrest(payload)
print(" testing five: ",result)
payload = "example4.txt"
result = detectForrest(payload)
print(" testing 30: ",result)


payload = "thirdInput.txt"
result = detectForrest(payload)
print("final result: ",result)
