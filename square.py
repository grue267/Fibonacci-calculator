a = 1
b = 1
def fibonacci(n):
    for _ in range(n):
        a, b = b, a + b
    return a

number = int(input("Enter which fibonacci number you'd like"))

print(fibonacci(number)
