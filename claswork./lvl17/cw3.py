# თუ მომხმარებლის ასაკი 18 ან მეტია, შეამოწმეთ მისი გამოცდის ქულა: თუ ქულა 90 ან მეტია, დაბეჭდეთ "Excellent", თუ ქულა 70 ან მეტია, დაბეჭდეთ "Good!", სხვა შემთხვევაში დაბეჭდეთ "Failed!". 2 - თუ მომხმარებლის ასაკი 18-ზე ნაკლებია: შეამოწმეთ მისი გამოცდის ქულა. თუ ქულა 80 ან მეტია, დაბეჭდეთ "Very good!", თუ ქულა 50 ან მეტია, დაბეჭდეთ "Passed!", სხვა შემთხვევაში დაბეჭდეთ "Failed."

qula = int(input("what is your qula? "))
age = int(input("what is your age? "))
if age >= 18:
    if qula >= 90:
        print("Excellent") 
    elif qula >= 70:
        print("Good")
    else:
        print("Failed")
elif age <= 18:
    print("seamowmet misi gamocdis qula")
    if qula >= 80:
        print("Very Good")
    elif qula >= 50:
        print("Passed")
    else:
        print("Failed")
