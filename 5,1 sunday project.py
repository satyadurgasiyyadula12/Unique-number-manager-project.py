"""
Project :Unique Number Manager
Problem

Create a program that removes duplicate numbers.

Requirements

Ask user to enter 10 numbers.

Store numbers in a list.

Convert the list to a set to remove duplicates.

Print:

Original list

Unique numbers

Using loops:

Print even numbers

Print odd numbers

Find largest number.

Example Input
Enter numbers: 2 4 5 2 7 8 5 9 4 1
Example Output
Original list: [2,4,5,2,7,8,5,9,4,1]
Unique numbers: {1,2,4,5,7,8,9}
Even numbers: 2 4 8
Odd numbers: 5 7 9 1
Largest number: 9

"""

a=list(map(int,input("Enter numbers:").split()))
b = set(a)
print("Original list:",a)
print("Unique numbers:",b)


print("Even numbers:", end=" ")
for n in b:
    if n % 2 == 0:
        print(n, end=" ")

print()

print("Odd numbers:", end=" ")
for n in b:
    if n % 2 != 0:
        print(n, end=" ")

print()
    

n= 0
for d in b:
   if d > n:
      n=d
print("Largest number:",n)


"""
OUTPUT:
Enter numbers:1 2 3 4 5
Original list: [1, 2, 3, 4, 5]
Unique numbers: {1, 2, 3, 4, 5}
Even numbers: 2 4 
Odd numbers: 1 3 5 
Largest number: 5


"""
    

    




