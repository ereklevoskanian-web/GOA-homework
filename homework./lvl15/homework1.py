# მომხმარებელს შემოატანინე ასაკი - age. თუ ასაკი 0-ზე ნაკლებია, დაბეჭდე "Invalid age". თუ ასაკი 18 ან მეტია, დაბეჭდე "Adult". სხვა შემთხვევაში დაბეჭდე "Minor".

age = 20

if age < 0:
    print ("invalide age")
elif age >= 18:
    print("adult")
else:
    print ("miror")