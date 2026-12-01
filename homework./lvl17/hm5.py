# მომხმარებელს შემოაყვანინე ასაკი და აქვს თუ არა ბილეთი - yes ან no. თუ ასაკი 18 ან მეტია: გამოითვალე, თუ ბილეთი აქვს, შეუძლია შესვლა; თუ ბილეთი არ აქვს, ვერ შევა. და თუ ასაკი 18-ზე ნაკლებია, დაბეჭდე "You are too young".

age = int(input("what is your age? "))
card = input("you have card? ")
if age >= 18:
    if card == "yes":
        print("seudzlia sesvla")
    elif card == "no":
        print("ver seva")
    elif age < 18:
        print("you are too young")