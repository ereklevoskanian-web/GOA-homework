# მომხმარებელს შემოატანინე ასაკი - int და ჰკითხე, აქვს თუ არა წევრობის ბარათი - yes ან no. თუ ასაკი 0-ზე ნაკლებია, დაბეჭდე "Invalid age". თუ ასაკი 18 ან მეტია და აქვს წევრობის ბარათი, დაბეჭდე "Welcome! You get a discount.". თუ ასაკი 18 ან მეტია, მაგრამ ბარათი არ აქვს, დაბეჭდე "Welcome!". თუ ასაკი 18-ზე ნაკლებია და აქვს ბარათი, დაბეჭდე "Entry allowed with membership.". სხვა შემთხვევაში დაბეჭდე "Entry not allowed.".

age = int(input("what is your age? "))
card = input(" you have card? ")

if age < 0:
    print ("invalid age ")
if age > 18 and card == "yes":
    print("Welcome! You get a discount")
if age > 18 and card == "no":
    print("Entry not allowed")