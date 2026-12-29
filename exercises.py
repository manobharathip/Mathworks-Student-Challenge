# MathWorks Student Challenge - Week 1
# Conditional and Loop Exercises

# 1. Check Even or Odd
n = int(input("Enter a number: "))
if n % 2 == 0:
    print("Even")
else:
    print("Odd")


# 2. Find the Largest of Two Numbers
a = int(input("Enter first number: "))
b = int(input("Enter second number: "))

if a > b:
    print("Largest:", a)
else:
    print("Largest:", b)


# 3. Print Numbers from 1 to 10
for i in range(1, 11):
    print(i)


# 4. Find the Sum of First N Natural Numbers
n = int(input("Enter N: "))
total = 0

for i in range(1, n + 1):
    total += i

print("Sum:", total)


# 5. Find the Factorial of a Number
n = int(input("Enter a number: "))
fact = 1

for i in range(1, n + 1):
    fact *= i

print("Factorial:", fact)
