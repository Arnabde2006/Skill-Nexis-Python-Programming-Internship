# Even/Odd & Prime Number Checker

num = int(input("Enter a number: "))

# Even or Odd
if num % 2 == 0:
    print(num, "is Even")
else:
    print(num, "is Odd")

# Prime or Not
if num <= 1:
    print(num, "is Not a Prime Number")
else:
    prime = True
    for i in range(2, num):
        if num % i == 0:
            prime = False
            break

    if prime:
        print(num, "is a Prime Number")
    else:
        print(num, "is Not a Prime Number")