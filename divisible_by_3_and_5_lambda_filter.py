Division = lambda A : (A % 3 == 0) and (A % 5 == 0)

def main():
    data = []
    print("Enter the numbers :")
    for i in range(4):
        x = int(input())
        data.append(x)
    print("Entered numbers is : ",data)

    div = list(filter(Division , data))
    print("Numbers divisible by 3 and 5 are : ",div)

if __name__ == "__main__":
    main()