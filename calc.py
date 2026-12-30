a = int(input("Enter a first number: "))
b = int(input("Enter a second number: "))
operators = input("Choose an operator(+,-,*,/): ")

if operators == "+":
    print(a+b)
elif operators=="-":
    print(a-b)
elif operators=="*":
    print(a*b)
elif operators=="/":
    print(a/b)
else:
    print("Invalid input!!")

    