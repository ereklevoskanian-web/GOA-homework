# მომხმარებელს შემოაყვანინე: ანგარიშზე არსებული თანხა, და თანხა, რომლის გამოტანაც სურს. თუ გამოსატანი თანხა ანგარიშზე არსებულ თანხაზე მეტია, დაბეჭდე "Insufficient balance". სხვა შემთხვევაში, შეამოწმე, არის თუ არა გამოსატანი თანხა 0-ზე მეტი. თუ კი, დაბეჭდე დარჩენილი თანხა; თუ არა, დაბეჭდე "Invalid amount".

balance = int(input("what is your money balance? "))
gamotana = int(input("what is tour gamotanil tanxa? "))
if gamotana > balance:
    print("Insufficient balance")
else:
    if gamotana > 0:
        print(balance - gamotana)
    if gamotana < 0:
        print("Invalid amount")