# მომხმარებელს შემოაყვანინე ტემპერატურა ცელსიუსში. 30-ზე მეტი — "Very Hot";  20-30 — "Warm";  10-19 — "Cool";  0-9 — "Cold";  0-ზე ნაკლები — "Freezing".

c = int(input("what is your c"))
if c > 30:
    print("Very Hot")
elif c > 20 and c < 30:
    print("warm")
elif c > 10 and c < 19:
    print("Cool")
elif c > 0 and c < 9:
    print("cold")
elif c < 0:
    print("Freezing")