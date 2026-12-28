from functools import reduce

Max = lambda x , y : x if x > y else y

def main():

    Data = []
    
    print("Enter the elements : ")
    for i in range(4):
        a = int(input())
        Data.append(a)
    print("Entered elements : ",Data)

    max = reduce(Max , Data)
    print("Maximum element is : ",max)

if __name__ == "__main__":
    main()