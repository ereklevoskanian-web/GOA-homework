# მომხმარებელს შემოაყვანინე მთელი რიცხვი. თუ რიცხვი დადებითია: შეამოწმე, ლუწია თუ კენტი. თუ ლუწია, დაბეჭდე "Positive Even"; თუ კენტია, დაბეჭდე "Positive Odd". თუ რიცხვი უარყოფითია: შეამოწმე, ლუწია თუ კენტი - დაბეჭდე "Negative Even" ან "Negative Odd". თუ ნულია, დაბეჭდე "Zero".

num = int(input("what is your num? "))
if num > 0:
    if num % 2 == 0:
        print("luwia")
    elif num % 2 == 1:
        print("kentia")
    elif num % 2 == 0:
        print("Positive Even")
    elif num % 2 == 1:
        print("Positive Odd") 
    elif num % 2 == 0:
        print("luwia")
    elif num % 2 == 1:
        print("kentia")
        print("Negative Even " or "Negative Odd")
    elif num == 0 :
        print("Zero")

    

    