CheckEven = lambda a: (a % 2 == 0)

def Filter(x,y):
    result = []

    for no in y:
        a = x(no)

        if (a == True):
            result.append(no)

    return result

def main():
    Data = []

    print("Enter th elements : ")

    for i in range(5):
        n = int(input())
        Data.append(n)

    print("Enterd list is : ",Data)

    even = list(filter(CheckEven,Data))

    print("Even numbers list : ",even)

if __name__ == "__main__":
    main()