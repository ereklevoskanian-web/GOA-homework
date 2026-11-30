# მომხმარებელს შემოაყვანინეთ მისი სახელი და პაროლი. თუ სახელი არის admin და პაროლი არის 12345, დაბეჭდოს "Login Successful", თუ მომხმარებლის სახელი სწორია, დაბეჭდოს "Incorrect password", თუ მომხმარებლის სახელი არასწორია, დაბეჭდოს "Icorrect username".

name = input("what is your name? ")
pasword = int(input("waht is your pasword? "))
if name == "admin" and pasword == 12345:
    print("Login Successful")
elif name == "admin":
    print("Incorrect password")
elif name != "admin":
    print("Icorrect username")