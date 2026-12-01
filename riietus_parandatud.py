nimi = input("Sisesta oma nimi: ").capitalize() # parandus : capitalize()
if not nimi.isalpha(): #parandus : lisasin ( : )
    print("Nimi peab olema ainult tähtedest!")
    nimi = "sõber".capitalize()

try:
    temp = float(input("Mitu kraadi on õues? ")) # parandus : toetab komaarve ( float() ) , eemaldatud isadigit()
except ValueError:
    print("Temperatuur peab olema arv! Võtan 0 kraadi.")
    temp = 0

vihm = input("Kas sajab vihma? (jah/ei) ").strip().lower() # parandus : lisasin lower(), kui vastus kirjutatakse suurte tähtedega

if temp < -10:
    riided = "talvejope, müts ja kindad"  # parandatud: kõige külmem temperatuur esimesena
elif temp < 5:
    riided = "soe jope ja müts"
elif temp < 15:
    riided = "kerge jope"
else:
    riided = "T-särk"

if vihm == "jah":  # parandus: kasutan võrdlemiseks == märki
    riided += " ja vihmavari" # parandus : lisasin "+" märk

print(f"{nimi}, õues on {temp} kraadi. Pane selga: {riided}.") # parandus : lisasin f

if temp >= 25 and vihm != "jah": # parandus : or => and
    print("Ära unusta päikesekreemi!")
elif temp <= -20:
    print("Väga külm! Mõtle, kas pead üldse välja minema.")