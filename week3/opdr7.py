leeftijd = int(input("vul hier je leeftijd: "))
gid = str (input("heb je een geldige id?: "))

if leeftijd >=18 and gid == "ja":
    print("klant is meerderjarig en heeft geldige id, klant mag 18+ producten kopen")

elif leeftijd >=18 and gid == "nee":
    print("klant is meerderjarig, maar bezit geen geldige id, klant mag geen 18+ producten kopen")

elif leeftijd <=18 and gid == "ja":
    print("klant heeft is minderjarig, maar bezit wel een geldige id, klant mag geen 18+ producten kopen")
else:
    print("klant is of minderjarig of heeft geen geldige id bij zich of beide")