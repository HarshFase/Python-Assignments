def Display(No):

    count = 0
    if No == 0:
        count = 1
    else:
        while No > 0:
            count += 1
            No //= 10
    return count

def main():
    
    z = abs(int(input("Enter number(s) : ")))
    y = Display(z)
    print("Number of digits : ",y)

if __name__ == "__main__":
    main()