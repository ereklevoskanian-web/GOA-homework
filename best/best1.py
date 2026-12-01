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
        