def fib_generator():
    a,b = 0,1
    while True:
        yield a
        a,b = b , a+b

n = int(input("Aapko kitne Fibonacci numbers dekhne hain? "))
gen = fib_generator()
result = []

for i in range(n):
    result.append(next(gen))

print(f"First {n} Numbers: ")
print(result)