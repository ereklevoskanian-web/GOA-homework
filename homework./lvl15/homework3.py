#  მომხმარებელს შემოატანინე ტემპერატურა - float. თუ ტემპერატურა 0-ზე ნაკლებია, დაბეჭდე "Freezing". თუ ტემპერატურა 0-დან 25-მდეა, დაბეჭდე "Normal". თუ ტემპერატურა 25-ზე მეტია, დაბეჭდე "Hot".

temperature = float(input("what is your temp?"))

if temperature < 0:
    print("Freezing")
elif temperature > 0 and temperature < 25:
    print("normal")
if temperature > 25:
    print("hot")