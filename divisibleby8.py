# Pradip : Write a program to check the if the number is divisible by 8 or not

n = int(input("Enter the number : "))
a = n // 8

if (n % 8 == 0):
    print(f"The number {n} is divisible by 8")
    print(f"{n } / 8 = {a}")
else: 
    print(f"The number {n} is not divisible by 8")