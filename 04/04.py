
def barcode(payload):
    ret = []
    with open(payload) as file:
       for code in [line.rstrip() for line in file]:
           print( code)


    product = 1
    for instructions in ret:
        product *= instructions

    return product



payload = "example.txt"
result = barcode(payload)
print("test example 1", result)