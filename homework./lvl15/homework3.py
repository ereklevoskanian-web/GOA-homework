temperature = float(input("what is your temp?"))

if temperature < 0:
    print("Freezing")
elif temperature > 0 and temperature < 25:
    print("normal")
if temperature > 25:
    print("hot")