fruits = ("apple",200,5)
(name,*price,kg) =fruits
print("Name: ",name)
print("Price: ",price)
print("KG: ",kg)

i = 0
while i < 5:
   print(i, end=' ')
   i += 1   
   if i == 3:
       break
else:
   print("Loop completed successfully") 