#  მომხმარებელს შემოატანინე ინტერნეტის მოხმარების რაოდენობა - float GB-ებში და ჰკითხე, არის თუ არა მომხმარებელი ახალი აბონენტი - yes/ ან no. თუ მოხმარება 0-ზე ნაკლებია, დაბეჭდე "Invalid usage". თუ მოხმარება 100 GB-ზე მეტია, დაბეჭდე "Unlimited package recommended". თუ მოხმარება 50-დან 100 GB-მდეა და მომხმარებელი ახალი აბონენტია, დაბეჭდე "50% discount on your package". თუ მოხმარება 50-დან 100 GB-მდეა, დაბეჭდე "Standard package recommended". სხვა შემთხვევაში დაბეჭდე "Basic package recommended".

internet = float(input("how meny GB heve ?"))
cvladi = input("you are new? ")

if internet < 0:
    print ("invalid usage")
if internet > 100:
    print ("Unlimited package recommended")
if internet > 50 and internet < 100 and cvladi == "yes":
    print ("50% discount on your package")
if internet > 50 and internet < 100:
    print ("Standard package recommended")
else:
    print ("Basic package recommended")