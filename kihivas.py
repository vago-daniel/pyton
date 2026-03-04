# 1. feladat
print("1. feladat: Heti aktivitás megadása")
aktivitas = input("Adja meg a heti aktivitást: ")
#itt bekeri az adatokat
# 2. feladat
print("2. feladat: A héten megtett távolság")

megtett_km = 0
#a megtett_km-ben fogja eltarolni a kilometereket, 0rol indul es ehhez fogja hozzaadni a kmeket
for betu in aktivitas:
    
    if betu == "U":
        megtett_km += 1
        
    elif betu == "G":
        megtett_km += 1
        
    elif betu == "F":
        megtett_km += 2
        
    elif betu == "K":
        megtett_km += 10

print("A héten megtett távolság:", megtett_km, "km")
#itt kiirja a megtett kmt

# 3. feladat
print("3. feladat")

vanU = False
vanG = False
vanF = False
vanK = False
#itt hamisra allitja alapallapotban, aztan nezi meg hogy mit csinalt meg a tag, es azokat igazra allitja
for betu in aktivitas:
    
    if betu == "U":
        vanU = True
        
    if betu == "G":
        vanG = True
        
    if betu == "F":
        vanF = True
        
    if betu == "K":
        vanK = True

jutalom = 0

if vanU and vanG and vanF and vanK: #ha mind a 4 igaz akkor kap csak jutalmat
    jutalom = 10
    print("Bravo! Jutalma meg 10 km.")
else:
    print("Nem jar jutalom.")


# 4. feladat
print("4. feladat")

osszes_km = megtett_km + jutalom
#osszeszamolja az egeszet jutalommal egyutt
print("A gyujtott kilometerek szama:", osszes_km)

if osszes_km >= 40: #ha 40 vagy annal tobb akkor teljesitve van a kihivas
    print("Gratulalok, kihivas teljesitve!")
else:
    print("Legkozelebb sikerul!")