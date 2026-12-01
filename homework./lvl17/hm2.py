# მომხმარებელს შემოაყვანინე გამოცდის ქულა (0-100).  90-100 — "Excellent";  70-89 — "Good";  50-69 — "Average";  0-49 — "Failed".

score = int(input("what is your score? "))
if score > 90 and score < 100:
    print("Excellent")
elif score > 70 and score < 89:
    print("Good")
elif score > 50 and score < 69:
    print("Average")
elif score >= 0 and score < 49:
    print("Failed")