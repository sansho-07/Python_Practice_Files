limit = 4
values =[]
while len(values)<=limit:
    n = int(input("Enter a numbers: "))
    values.append(n)
print(values)

max = values[0]
min = values[0]
for i in range(len(values)):
    if min>values[i]:
        min = values[i]
    if values[i]>max:
        max = values[i]
print("Min: ",min)
print("Max: ",max)