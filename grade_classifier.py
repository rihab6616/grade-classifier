# Grade classifier: turns a student's mark into a grade

mark = int(input("What was your mark? "))

if mark < 0 or mark > 100:
    print("That's not a valid mark.")
elif mark >= 80:
    print("You got an A.")
elif mark >= 60:
    print("You got a B.")
elif mark >= 50:
    print("You got a C.")
elif mark >= 40:
    print("You got a D.")
else:
    print("You failed.")
