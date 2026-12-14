a = int(input("Enter first number:"))
b = int(input("Enter second number:"))

op = input("operation(+,-,/,*) :")

if op == "+":
    sum = a + b
    print(f"Sum of number {a} and {b} is {sum}")

elif op =="-":
        sub = a - b
        print(f"Subtraction of number {a} and {b} is {sub}")

elif op =="/":
    if b != 0 : 
        div = a / b
        print(f"Division of number  {a} and {b} is {div}")
    else:
         print(f"{a} is not divide by zero.")

elif op =="*":
    mul = a * b
    print(f"multiplication of numbers {a} and {b} is {mul}")

else:
    print(f"Given operator is invalid.")