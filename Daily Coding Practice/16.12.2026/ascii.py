char = input("Enter a character: ")
ch = ord(char)

if 65 <= ch <= 90:
    print("UpperCase Alphabet")
elif 97<= ch <= 122:
    print("LowerCase Alphabet")
elif 48<= ch <= 57:
    print("Digit")
else:
    print("Special Character")