age = int(input("what is your age? "))
card = input(" you have card? ")
if age < 0:
    print ("invalid age ")
if age > 18 and card == "yes":
    print("Welcome! You get a discount")
if age > 18 and card == "no":
    print("Entry not allowed")