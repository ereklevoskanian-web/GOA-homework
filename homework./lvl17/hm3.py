# მომხმარებელს შემოაყვანინე რიცხვი 1-დან 7-მდე. თუ შემოიტანს 1-ს, დაბეჭდე Monday, 2-ზე Tuesday, 3-ზე Wednesday, 4-ზე Thursday, 5-ზე Friday, 6-ზე  Saturday, 7-ზე Sunday. თუ სხვა რიცხვს შეიყვანს, დაბეჭდე "Invalid day".

num = int(input("what is your num? "))
if num == 1:
    print("Mondey")
elif num == 2:
    print("Tuesday")
elif num == 3:
    print("Wednesday")
elif num == 4:
    print("Thursday")
elif num == 5:
    print("Friday")
elif num == 6:
    print("Saturday")
elif num == 7:
    print("Sunday")
else:
    print("invalide day")