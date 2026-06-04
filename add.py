int n1 = int(input("Enter a number: "))
int n2 = int(input("Enter another number: "))
int choice = int(input("Enter 1 for addition or 2 for subtraction: "))

def add(a, b):
    return a + b
result = add(n1, n2)


def subtract(a, b):
    return a - b
result = subtract(n1, n2)


if choice == 1:
    result = add(n1, n2)
    print("The sum of", n1, "and", n2, "is:", result)
elif choice == 2:
    result = subtract(n1, n2)
    print("The difference between", n1, "and", n2, "is:", result)
else:
    print("Invalid choice")
