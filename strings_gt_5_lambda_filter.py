words = lambda A : len(A) > 5

def main():
    string = []

    print("Enter words :")
    for i in range(4):
        n = input()
        string.append(n)
    print("Entered words are : ",string)

    w = list(filter(words , string))
    print("Words having lenght greather than 5 : ",w)

if __name__ == "__main__":
    main()