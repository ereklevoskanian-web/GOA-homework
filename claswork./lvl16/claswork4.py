dey = input("what is your day ? ")
ticket = int(input("what is your ticket many? "))
age = int(input("what is your age? "))
if dey == "kvira" and age > 18 and age <29:
    print((ticket-(ticket*30)/100)) 
else:
    print(ticket)