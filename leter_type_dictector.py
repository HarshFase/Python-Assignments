def CheckVowel(ch):

    if ch.lower() in 'aeiou':
        print("Vowel")
    else:
        print("Consoant")

def main():

    A = input("Enter a character : ")

    ch = CheckVowel(A)

if __name__ == "__main__":
    main()