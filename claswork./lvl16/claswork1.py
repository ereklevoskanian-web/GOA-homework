# მომხმარებელს შემოატანინეთ მისი ასაკი შემდეგ კითხეთ რამდენიხნით სურს მას დროში მოგზაურობა, შემდეგ დაითვალეთ რამდენი წლის იქნება დროში მოგზაურობის შემდეგ და თუ ის იქნება 100 ზე მეტი წლის გამოიტანეთ დაბეჭდეთ "ერრორ" სხვა შემთხვევაში დაბეჭდეთ რომ დროში მოგზაურობა წარმატებით განხორციელდებოდა

age = int(input("what is your age? "))
drosi_mozauroba = int(input("ramdeni weli ginda drosi mogzauroba? "))
total = age + drosi_mozauroba
if total > 100:
    print("error")
else:
    print("warmatebit dasrulda drosi mogzauroba!!!")