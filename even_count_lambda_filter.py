Even = lambda A : (A % 2 == 0)

def main():
    Data = []
    print("Enter the elements : ")
    for i in range(4):
        n = int(input())
        Data.append(n)
    print("Entered elements are : ",Data)

    even = list(filter(Even , Data))

    count = len(even)

    print("Count of even number : ",count)

if __name__ == "__main__":
    main()