CheckOdd = lambda A : (A % 2 != 0)

def filter(A , B):
    Data = []

    for no in B:
            a = A(no)
    
            if (a == True):
                Data.append(no)

    return Data

def main():
    Data = []

    print("Enter the elements : ")

    for i in range(5):
        b = int(input())
        Data.append(b)

    print("Entered list is : ",Data)

    odd = list(filter(CheckOdd,Data))

    print("Odd number list is  : ",odd)

if __name__ == "__main__":
    main()