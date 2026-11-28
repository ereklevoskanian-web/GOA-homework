# მომხმარებელს შემოატანინე გამოცდის ქულა - int. თუ ქულა 0-ზე ნაკლებია ან 100-ზე მეტია, დაბეჭდე "Invalid score". თუ ქულა 90 ან მეტია, დაბეჭდე "Excellent". თუ ქულა 70-დან 89-მდეა, დაბეჭდე "Good". თუ ქულა 50-დან 69-მდეა, დაბეჭდე "Passed". სხვა შემთხვევაში დაბეჭდე "Failed".

point = int(input("enter your point: "))

if point >=0 or point > 100:
    print("invalid score")
if point >= 90:
    print("Excellent")
if point > 70 and point < 89:
    print ("good")
if point > 50 and point < 69:
    print("Passed")
else:
    print ("failed")
