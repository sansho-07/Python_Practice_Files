# n = int(input("Ennter a number: "))
# for i in  range (1, 11):
#     print(f"{n} X {i} = {n *i}")

limit = int(input("Enter a limit for sets: "))
numbers = []
while len(numbers)<=limit:
    n = int(input("Enter numbers: "))
    numbers.append(n)
print("Set of numbers: ",numbers)

for num in numbers:
    print("Multiplecation table for ",num)
    for i in range(1,11):
         print(f"{num} X {i} = {num *i}")