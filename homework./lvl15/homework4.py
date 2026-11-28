# მომხმარებელს შემოატანინე პაროლი. თუ პაროლი ცარიელია, დაბეჭდე "Password is empty". თუ პაროლი "python123"-ის ტოლია, დაბეჭდე "Correct password". სხვა შემთხვევაში დაბეჭდე "Wrong password".

pasword = input("what is your pasword? ")

if pasword == "nothing":
    print("pasword is empty" )
elif pasword == "python123":
    print(" correct pasword")
else:
    print("wrong pasword")