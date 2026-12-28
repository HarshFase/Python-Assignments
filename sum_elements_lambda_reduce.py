from functools import reduce

Addition = lambda A,B : A+B

def main():
    Data = []

    print("Enter the elements : ")

    for i in range(4):
        a = int(input())
        Data.append(a)

    print("Entered list is : ",Data)

    RData = reduce(Addition,Data)

    print("Addition of all elements : ",RData)

if __name__ == "__main__":
    main()