def Grade(a):

    if a >= 75:
        print("Distinction")

    elif a >= 60:
        print("First Class")

    elif a >= 50:
        print("Second Class")

    else:
        print("Fail")

def main():

    grade = int(input("Enter Marks : "))

    Grade(grade)

if __name__ == "__main__":
    main()