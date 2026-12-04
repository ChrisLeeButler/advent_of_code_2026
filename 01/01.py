import heapq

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

def find_whatsits(payload):
    count = {}

    with open(payload,"r") as file:
        for line in file:
            if line not in count:
                count[line] = 1
            else: 
                count[line] += 1
    bottom3 = heapq.nsmallest(3, count.items(), key=lambda x: x[1])
    first, second, third = bottom3
    print("first:",first[0]," second:", second[0]," third: ",third[0])
    return int(first[0]) * int(second[0]) * int(third[0])

payload = "dayExample.txt"
result = find_gizmos(payload)
print("The example result should be 186276: ",result)
payload = "day1Input.txt"
result = find_gizmos(payload)
print("The full result is: ", result)


result = find_whatsits(payload)
print("The min result is: ", result)


