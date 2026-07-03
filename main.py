mark=int(input("Enter mark:"))
if mark<0:
    print("Invalid mark")
elif mark >100:
    print("Invalid mark")
elif mark >=90:
    grade= "A"
    print(f"Grade: {grade}")
elif mark >=80:
    grade= "B"
    print(f"Grade: {grade}")
elif mark >=70:
    grade= "C"
    print(f"Grade: {grade}")
elif mark >=60:
    grade= "D"
    print(f"Grade: {grade}")

else:
    grade= "F"
    print(f"Grade: {grade}")
