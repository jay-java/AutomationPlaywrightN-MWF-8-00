# 1. if else
a = 10
b = 10
if a >= b:
    print("a is greater than b")
else:
    print("a is less than b")

# 2.nested if
age = int(input("Enter your age: "))
if age > 18:
    if age < 55:
        print("you are eligible")
    else:
        print("age is greater than 18 but not less than 55")
else:
    print("age is less than 18")

# 3.elif
m = int(input("Enter your marks: "))
if m < 33:
    print("failed!")
elif m >= 33 and m <= 60:
    print("Pass class")
elif m >= 61 and m <= 70:
    print("C grade")
elif m >= 71 and m <= 80:
    print("B grade")
elif m >= 81 and m <= 90:
    print("A grade")
elif m >= 91 and m <= 100:
    print("A+ grade")
else:
    print("invalid input")

#match
print("1.English 2.HIndi 3.Gujarati")
choice = int(input("Enter your choice: "))
match choice:
    case 1:
        print("you selected english")
    case 2:
        print("you selected hindi")
    case 3:
        print("you selected gujarati")
    case _:
        print("invalid input")
