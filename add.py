int n1 = int(input("Enter a number: "))
int n2 = int(input("Enter another number: "))

def add(a, b):
    return a + b
result = add(n1, n2)
print("The sum of", n1, "and", n2, "is:", result)

def subtract(a, b):
    return a - b
result = subtract(n1, n2)
print("The difference between", n1, "and", n2, "is:", result)
