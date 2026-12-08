def detectForrest(payload):
    count = 0 
    grid = []

    def search(r,c, run, rise):
        nonlocal count
        nonlocal grid
        nonlocal rows
        nonlocal cols
        if not grid[r][c] == "#": return
        topRight = [r + rise ,c + run]
        bottomRight = [topRight[0] + run, topRight[1] - rise]
        bottomLeft = [r + run , c - rise]
        cords = [[r,c],topRight,bottomLeft,bottomRight]
        for cord in cords:
            if  not (cord[0] >= 0 and cord[0] < rows and cord[1] >= 0 and cord[1] < cols):
                return 

        if grid[topRight[0]][topRight[1]] == "#" and grid[bottomRight[0]][bottomRight[1]] == "#" and grid[bottomLeft[0]][bottomLeft[1]] == "#":
            count += 1
        search(r,c, run , rise + 1)
        if rise == 0:
            search(r,c, run + 1, 0)




    with open(payload) as file:
        grid = [line.rstrip() for line in file]
        if not grid: return 0
        rows = len(grid)
        if rows == 0: return 0
        cols = len(grid[0])

        for r in range(rows):
            for c in range(cols):
                if grid[r][c] == "#":
                    search(r,c,1,0)

    
    return count
    


print("the first 4 should be 1")
payload = "example1.txt"
result = detectForrest(payload)
print(" testing one: ",result)
payload = "exampleRot1.txt"
result = detectForrest(payload)
print(" testing rot 1: ",result)
payload = "exampleRot2.txt"
result = detectForrest(payload)
print(" testing  rot two: ",result)
payload = "exampleRot3.txt"
result = detectForrest(payload)
print(" testing rot 3: ",result)

print(" the next 2 should be 6")
payload = "exampleRot4.txt"
# payload = "03/exampleRot4.txt"
result = detectForrest(payload)
print(" testing rot 4: ",result)
payload = "exampleRot5.txt"
result = detectForrest(payload)
print(" testing rot 5: ",result)


payload = "exampleRot6.txt"
result = detectForrest(payload)
print(" testing rot 6 should be 5: ",result)
payload = "exampleRot7.txt"
result = detectForrest(payload)
print(" testing rot 7 should be 196: ",result)



payload = "thirdInput.txt"
result = detectForrest(payload)
print("final result: ",result)
