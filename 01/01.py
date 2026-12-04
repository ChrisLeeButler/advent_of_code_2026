def find_gizmos(payload):
    count = {"":0}
    first = ""
    second = ""
    third = ""

            

    with open(payload,"r") as file:
        for line in file:
            if line not in count:
                count[line] = 0
            count[line] += 1
            firstCount = count[first]
            secondCount = count[second]
            thirdCount = count[third]
            currCount = count[line]
    
            if currCount >= firstCount and line != first:
                third = second
                second = first
                first = line
            elif currCount >= secondCount and line != second and line != first:
                third = second
                second = line
            elif currCount >= thirdCount and line != first and line != second:
                third = line
    print("first:",first," second:", second," third: ",third)
    return int(first) * int(second) * int(third)

payload = "dayExample.txt"
result = find_gizmos(payload)
print("The example result should be 186276: ",result)
payload = "day1Input.txt"
result = find_gizmos(payload)
print("The full result is: ", result)
