# მომხმარებელს შემოატანინე ნივთის ფასი - float და ჰკითხე, არის თუ არა სტუდენტი - yes ან no. თუ ფასი 0-ზე ნაკლებია ან 0-ის ტოლია, დაბეჭდე "Invalid price". თუ მომხმარებელი სტუდენტია - yes, და ფასი 100 ლარზე მეტია, დაბეჭდე "20% discount". თუ მომხმარებელი სტუდენტია, დაბეჭდე "10% discount". სხვა შემთხვევაში დაბეჭდე "No discount".


cvladi = input("you are student? ")
fasi = float(input("ra girs es nivti? "))

if fasi <= 0:
    print ("Invalid price")
if cvladi == "yes" and fasi > 100:
    print ("20% discount")
if cvladi == "yes":
    print ("10% discount")
else:
    print ("no discount")
