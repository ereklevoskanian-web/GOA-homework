# მომხმარებელს შემოატანინე ხელფასი - float და სამუშაო გამოცდილება წლების მიხედვით - int. თუ ხელფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid salary". თუ გამოცდილება 5 წელზე მეტია, დაბეჭდე "Salary increased by 20%". თუ გამოცდილება 2-დან 5 წლამდეა, დაბეჭდე "Salary increased by 10%". სხვა შემთხვევაში დაბეჭდე "No salary increase".

xelfasi = float(input("ra aris seni xelfasi? ? "))
gamocdileba = int(input("ramdeni xania rac musaob?"))

if xelfasi <= 0:
    print("invalide price" )
if gamocdileba > 5:
    print("Salary increased by 20%" )
if gamocdileba <=2 and gamocdileba < 5:
    print("Salary increased by 10%" )
else:
    print("No discount" )