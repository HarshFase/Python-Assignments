def main():

    Data = []

    print("Enter numbers : ")

    for i in range(5):
        n = int(input())
        Data.append(n)

    print("Entered list is : ",Data)

    squares = list(map(lambda x : x ** 2,Data))

    print("List of square of each number is : ",squares)

if __name__ == "__main__":
    main()