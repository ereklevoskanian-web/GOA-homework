cvladi = int(input("waht is your num? "))
age = int(input("what is your age? "))
score = int(input("what is your score? "))
name = input("waht is your name? ")
username = input("waht is your username? ")
# cvladi 
if cvladi > 18:
    if cvladi <17:
        print("you are good")
    elif cvladi > 18:
        print("good boy")
    else:
        print("normal")
# age
if age > 30:
    if age > 40:
        print("nahh")
    elif age < 20:
        print("young")
    else:
        print("normal boy")
# score
if score > 50:
    if score > 70:
        print("normal score") 
    elif score > 90:
        print("very good")
    else:
        print("normal score")
# name
if name > "saba":
    if name == "erekle":
        print("normal name")
    elif name == "aleqsandre":
        print("long name")
    else:
        print("short name ")
# username
if username == "voskaniani":
    if username == "voskana":
        print("good")
    elif username == "voskanian":
        print("nice")
    elif username == "voskan":
        print("nahhh")
    elif username == "vosk":
        print("nah good")
    else:
        print("bruh stupid")

# 2 
num = int(input("waht is your num"))
num1 = int(input("waht is your num"))
num2 = int(input("waht is your num"))
num3 = int(input("waht is your num"))
num4 = int(input("what is your num"))
num5 = int(input("waht is your num"))
if num % num1 == 0:
    if num% num1 == 1:
        print("num % num1 == kenti")
    elif num % num2 == 0:
        print("num % num2 == luwi")
if num % num3 == 0:
    if num % num4 == 1:
        print("num % num4 == kenti")
    elif num % num5 == 0:
        print("num % num5 == luwi") 
    else:
        print("normal")
if num1 % num2 == 1:
    if num1 % num2 ==1:
        print("num1 % num2 == kenti")
    elif num1 % num3 == 0:
        print("num1 % num3 == luwi")
    elif num1 % num4 == 1:
        print("num1 % num4 == kenti")
    elif num1 % num5 == 0:
        print("num1 % num5 == luwi")
    else:
        print("not normal")
if num2 % num3 == 0:
    if num2 % num3 == 0:
        print("num2 % num3 == luwi")
    elif num2 % num4 == 1:
        print("num2 % num4 == kenti")
    elif num2 % num5 == 0:
        print("num2 % num5 == 0")
    else:
        print("not bad")
if num3 % num4 == 0:
    if num3 % num4 == 0:
        print("num3 % num4 == 0")
    elif num3 % num5 == 1:
        print("num3 % num5 == 1")
    else:
        print("good")
if num4 % num5 == 0:
    if num4 % num5 == 0:
        print("num4 % num5 == 0")
else:
    print("?")

# 3 
point = int(input("waht is your point? "))
if point > 50:
    if point < 40:
        print("not good")
    elif point > 50 and point < 59:
        print("normal")
    elif point > 60 and point < 69:
        print("good")
    elif point > 70 and point < 79:
        print("nice")
    elif point > 80 and point < 100:
        print("very nice")
    else:
        print("nah")
point1 = int(input("waht is your point? "))
name = input("waht is your name? ")
if point > 70 and name >= "erekle":
    if point > 80 and name == "gio":
        print("good")
    elif point < 50 and name == "lasa":
        print("not")
    elif point > 90 and point < 100 and name == "erekle":
        print("very nice")
    else:
        print("dont")
if point > 50 and name == "gio":
    if point > 100 and name == "gio":
        print(not False)
    elif point > 80 and name == "sandro":
        print(not True)
name = input("waht is your name? ")
name1 = input("waht is your name? ")
if name > name1:
    if name < name1:
        print(not False)
    elif name == name1:
        print(not True)
    elif name > name1:
        print(not False)
    elif name >= name1:
        print(not True)
    elif name <= name1:
        print(not False)
    elif name1 >= name:
        print(not True)
    else:
        print("??")
else:
    print("back")
# 4 
money = int(input("waht is your money? "))
dad_name = input("waht is your dad name? ")
if money > 70 and dad_name == "lasa":
    if money > 150 and dad_name == "mishka":
        print("relax")
    elif money > 80:
        print("ok")
    elif dad_name == "saba":
        print("okey")
    elif dad_name == "erekle" and money > 500:
        print("oh me god")
    elif money > 700:
        print("good good")
    elif dad_name == "gio":
        print("ok ok")
    else:
        print("bayyy")
else:
    print("nice nice")

# 4
qula = int(input("what is your qula? "))
name_mom = input("waht is your mom name? ")
if qula > 80 and name_mom == "lali":
    if qula < 70 and name_mom == "lizi":
        print("good boy")
    elif qula > 100 and name_mom == "natia":
        print("good luck")
    elif qula > 90 and qula < 100 and name_mom == "ammm":
        print("mokleddd")
    elif name_mom == "vinme":
        print("oimee")
else:
    print("???????")
# % nastiani gayofa 
# // unasto gayofa

# if block = qvevit weria
# age = int(input("waht is your age?"))
# num = int(input("waht is your num?"))
# if age > 50 and num > 50
#   if num > 50 and age < 20
        # print("good")

# and - და 
# if - თუ 
# elif - სხვა შემთხვევაში
# else - სხვა შემთხვევაში, იწერება იმ დროს როცა if და elif- ში, არცერთში არ წერია სწორი პასუხი

# true - ჭეშმარიტი 
# false - არასწორი
# not - not არის ფუნქცია რომელიც შექმნილია მხოლოდ true და false - სთვის მაგალითად თუ დავწერთ (not False)- true და (not True)- false. 
# .... == 1 = kenti 
# .... == 0 = luwi
# > - მეტია, <- ნაკლებია, == - ტოლია, %- ნაშთიანი გაყოფა, //- უნაშთო გაყოფა. 


