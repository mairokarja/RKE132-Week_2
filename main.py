"""Kirjuta programm, mis küsib kasutajalt, mis päev on homme (tööpäev v. puhkepäev), ning väljastab vastuse põhjal sobiva sõnumi. Kui kasutaja ütleb et tööpäev (Ma lähen magama, head ööd!) või puhkepäev (Veel üks osa Netfliksist)"""
#Alusta programm
#Küsi kasutajalt: "Mis päev on homme?" (tööpäev/puhkepäev)
#Salvesta vastus muutujasse day.
#Kui day on võrdne sõnada "tööpäev", siis väljasta ekraanile : "Ma lähen magama, head ööd!"
#Muidu, kui day on võrdne sõnaga "puhkepäev", siis väljastab ekraanile: "Veel üks osa Netflixist".
#Muidu (kui sisestus pole õige), siis väljasta ekraanile: "Vale väärtus".
#Lõpeta programm


""" day = input("Mis päev on homme? (tööpäev/puhkepäev):")
if day == "tööpäev" : 
    print("Ma lähen magama, head ööd!")
elif day == "puhkepäev": 
    print("Veel üks osa Netfliksist!")
else :
    print("Vale väärtus") """

#finantsnõustaja

""" print("Tere tulemast programmi ´finantsnõustaja`!")
print("Sinu isiklik nõustaja ei tee emotsionaalseid oste.")
money = int(input("Kui palju sul on praegu raha?"))

if money < 2500 :
    print("Sul pole veel piisavalt raha. Ole kannatlik ja kogu edasi!")
elif money == 2500:
    print("Palju õnne oled raha kokku saanud")
else: 
    print("Saad lubada telefoni ja kohvi") """


#Sammulugeja 
#Eesmärk teha 10000 sammu päevas
#Programm küsib kui palju oled samme teinud ja annab tagasisidet 
#-<50: Oled alles poolel teel
#-<73: Peaaegu kohal
#-=>100: Eesmärk täidetud

Goal = 10000
Steps = int(input("Mitu sammu oled täna juba teinud?:"))
percent = (Steps/Goal) * 100
if percent < 50:
    print("Oled alles poolel teel, liigu edasi!")
elif percent < 75:
    print("Tubli, oled peaaegu kohal!")
elif percent <100:
    print ("Suurepärane, oled peaaegu kohal!")
else:
    print("Palju õnne, oled oma eesmärgi täitnud")
