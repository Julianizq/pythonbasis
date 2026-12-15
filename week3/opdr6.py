prijs = float(input("vul hier de prijs is in: $"))
lidmaatschap = str(input("ben je lid? "))

if lidmaatschap == "ja" :
    print( "$",prijs * 0.9)

else:
    print("$",prijs)