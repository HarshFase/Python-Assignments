from functools import reduce

Mini = lambda x , y : x if x < y else y

def main():
    Data = []

    print("Enter the elemnets : ")
    for i in range(4):
        n = int(input())
        Data.append(n)
    print("Entered list : ",Data)

    mini = reduce(Mini , Data)
    print("Minimum element is : ",mini)

if __name__ == "__main__":
    main()