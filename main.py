def powers_of_three(n):
    for i in range(n):
        yield 3 ** i

for val in powers_of_three(5):
    print(val)