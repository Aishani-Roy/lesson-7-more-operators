char=input("enter a single charecter")
if type (char) is str and len(char)==1:
    print("valid input")
else:
    print("I TOLD YOU TO PRINT ONE CHARECTER")
ascii_val=ord(char)
print("the ascii value of",char,"is",ascii_val )

if ascii_val >= 65 and ascii_val <= 90:

    print("its a Uppercase Letter")

elif ascii_val >= 97 and ascii_val <= 122:

    print("its a Lowercase Letter")

elif ascii_val >= 48 and ascii_val <= 57:

    print("its a Digit")

elif ascii_val == 32:

    print("its Space")

else:

    print("its a Special Character")    