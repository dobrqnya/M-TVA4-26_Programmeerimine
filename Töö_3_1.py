# 18. Antud on naturaalarvud 20-st kuni 50-ni. Väljasta need arvud, mis jaguvad 3-ga, aga ei jagu 5-ga.
# Käime läbi kõik arvud 20st 51 ni
for i in range(20,51):
    #Kontrollime et arvud jagavad 3-ga ja ei jagu 5-ga
    if i % 3 == 0 and i % 5 != 0 :
        print(i)

# Tase 2 1. Sisestatakse 15 arvu. Leia, mitu neist on täisarvud.
count = 0 # Teeme loendur, et tulevikus loenda täisarvud
# Teeme tsüklit et toodelda arvud 15 korda
for a in range(15):
    arv = float(input("Sisetage arv : "))
    # Kontrollime kas arv on täisarv või mitte
    if arv.is_integer():
        count += 1 # Kui ta on täisarv siss lisame loendurile + 1
print("Täisarvude arv on : ", count)

# Tase 2 16. Kirjuta programm, mis väljastab read järgmisel kujul:

# Loome tabeli 9 x 9
for b in range(1, 10):
    for c in range(1, 10):
        # Kontrollime esimest veergu ja peadiagonaali
        if b == c :
            print(b, end= " ")
        else:
            print(0, end= " ")
    print() # Liigume järgmisele reale

# Tase 2 29. Kirjuta programm, mis väljastab read järgmisel kujul:
# Käime läbi kõik read
for i in range(1, 10):
    for j in range(1, 10): # Käime läbi kõik veerud
        if j == 1 or i == j:  # Kui on esimene veerg või diagonaal, siis X
            print("X", end=" ")
        else:
            print(0, end=" ") # Muidu väljastame 0
    print()

# Tase 2 14. Koosta programm, mis arvutab arvude 1 kuni N korrutise. N väärtus genereeritakse juhuslikult.
import random
# Genereerime juhusliku arvu
N = random.randint(1, 10)
# Algväärtustame korrutise
korrutis = 1
# Korrutame arvud 1 kuni N
for i in range(1, N + 1):
    korrutis *= i
# Väljastame tulemuse
print("Arv:", N)
print("Korrutis:", korrutis)