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
