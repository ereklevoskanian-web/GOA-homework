card = int(input("what is your card many?"))
age = int(input("what is your age? "))

if age <= 7:
    print("ufaso aris barati")
elif age >= 65:
    print((card-(card*40)/100))
elif age > 18 and age < 29:
    print(card-(card*20)/100)
else:
    print(card)
