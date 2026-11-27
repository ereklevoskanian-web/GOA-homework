# შეაყვანინე მომხმარებელს სახელი და ასაკი.
# შეამოწმე, არის თუ არა სახელი "Nika" ან ასაკი 18-ზე მეტი.
# გამოიყენე or.


name = str(input("what is your name? "))
age = int(input("what is your age? "))
name_nika = "nika" 
print (f"{name==name_nika or age==18}")