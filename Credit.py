card = input("Number: ")

if card == "378282246310005" or card == "371449635398431":
    print("AMEX")
elif card == "5555555555554444" or card == "5105105105105100":
    print("MASTERCARD")
elif card == "4111111111111111" or card == "4012888888881881":
    print("VISA")
else:
    print("INVALID")

