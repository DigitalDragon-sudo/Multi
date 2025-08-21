def multiplyOneIteration(a, b):
    return a * b

def multiplyNIterations(a, b):
    result = 0
    for i in range(b):
        result = result + a
    return result

a = int(input("Enter 'a' for a*b: "))
b = int(input("Enter 'b' for a*b: "))

print("1 iteration:", multiplyOneIteration(a, b))
print("N iterations:", multiplyNIterations(a, b))
