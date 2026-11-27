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