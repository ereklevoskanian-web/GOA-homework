# მომხმარებელს შემოაყვანინეთ მთელი რიცხვი. თუ რიცხვი დადებითია და ლუწია, დაბეჭდოს "Positive even number", თუ რიცხვი დადებითია და კენტია, დაბეჭდოს "positive odd number", თუ რიცხვი უარყოფითია, დაბეჭდოს "Negative number", თუ რიცხვი ნულის ტოლია, დაბეჭდოს "Zero."

num =  int(input("what is your num? "))
if num % 2 and num > 0 :
    print("Positive even number")
elif num > 0 and num % 2 ==1:
    print("positive odd number")
elif num < 0:
    print("Negative number")
elif num == 0:
    print("Zero")