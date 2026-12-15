gewicht = float(input("vul hier je gewicht in kg: "))
lengte = float(input("vul hier je lengte in m: "))
bmi = (gewicht / lengte ** 2 )

if bmi < 18.5:
    print("ondergewicht")

elif bmi < 25:
    print("normaal/gezond gewicht")
elif bmi < 30:
    print("overgewicht")

else :
    print("obesitas")