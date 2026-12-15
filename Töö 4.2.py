
ikoodid = []
arvud = []
naised = []
mehed = []
kontrollitud = 0

while True:
    # Küsime kasutajalt isikukoodi
    kood = input("Sisestage oma isikukood (lõpetamiseks STOP): ")

    # Kui kasutaja kirjutab STOP, lõpetame programmi
    if kood.lower() == 'stop':
        break

    # Kontrollime, kas sisestatud kood sisaldab ainult numbreid
    while not kood.isdigit():
        print("Vale kood!")
        kood = input("Sisestage kood numbritega: ")

        if kood.lower() == 'stop':
            break

    if kood.lower() == 'stop':
        break

    # Loendame, mitu koodi on kontrollitud
    kontrollitud += 1

    # Isikukood peab olema 11 numbrit pikk
    if len(kood) != 11:
        print("Vale pikkus!")
        arvud.append(kood)
        continue

    # Isikukoodi esimene number näitab sugu ja sünniaega
    elif int(kood[0]) not in range(1, 7):
        print("Sisestage uus kood!")
        arvud.append(kood)
        continue

    # Võtame isikukoodist sünniaasta, kuu ja päeva
    aasta = int(kood[1:3])
    kuu = int(kood[3:5])
    paev = int(kood[5:7])

    # Lisame sünniaastale õige sajandi
    if int(kood[0]) in (1, 2):
        aasta += 1800
    elif int(kood[0]) in (3, 4):
        aasta += 1900
    elif int(kood[0]) in (5, 6):
        aasta += 2000

    # Kontrollime, kas tegemist on liigaastaga
    if aasta % 400 == 0:
        liigaasta = True
    elif aasta % 100 == 0:
        liigaasta = False
    elif aasta % 4 == 0:
        liigaasta = True
    else:
        liigaasta = False

    # Määrame, mitu päeva on valitud kuus
    paevade_arv = 0

    if kuu == 1:
        paevade_arv = 31
    elif kuu == 2 and liigaasta:
        paevade_arv = 29
    elif kuu == 2:
        paevade_arv = 28
    elif kuu == 3:
        paevade_arv = 31
    elif kuu == 4:
        paevade_arv = 30
    elif kuu == 5:
        paevade_arv = 31
    elif kuu == 6:
        paevade_arv = 30
    elif kuu == 7:
        paevade_arv = 31
    elif kuu == 8:
        paevade_arv = 31
    elif kuu == 9:
        paevade_arv = 30
    elif kuu == 10:
        paevade_arv = 31
    elif kuu == 11:
        paevade_arv = 30
    elif kuu == 12:
        paevade_arv = 31

    # Kontrollime, kas kuu ja päev on õiged
    if kuu < 1 or kuu > 12:
        print("Vale sünnipäev!")
        arvud.append(kood)
        continue
    elif paev < 1 or paev > paevade_arv:
        print("Vale sünnipäev!")
        arvud.append(kood)
        continue

    # Kontrollnumbri arvutamiseks kasutame kahte kaalude listi
    kaalud_1 = [1, 2, 3, 4, 5, 6, 7, 8, 9, 1]
    kaalud_2 = [3, 4, 5, 6, 7, 8, 9, 1, 2, 3]

    summa = 0

    # Korrutame esimesed 10 numbrit esimese kaalude listiga
    for i in range(10):
        summa += int(kood[i]) * kaalud_1[i]

    # Leiame jäägi 11-ga jagamisel
    kontroll = summa % 11

    # Kui jääk on 10, kasutame teist kaalude listi
    if kontroll == 10:
        summa = 0

        for i in range(10):
            summa += int(kood[i]) * kaalud_2[i]

        kontroll = summa % 11

        # Kui ka teine jääk on 10, siis kontrollnumber on 0
        if kontroll == 10:
            kontroll = 0

    # Määrame alguses soo väärtuseks mees
    sugu = 'Mees'

    # Võrdleme arvutatud kontrollnumbrit isikukoodi viimase numbriga
    if kontroll == int(kood[10]):
        print("Õige isikukood")

        # Võtame isikukoodist sünnikoha koodi
        haigla_kood = int(kood[7:10])
        haigla = "teadmata haigla"

        # Leiame haigla sünnikoha koodi järgi
        if 1 <= haigla_kood <= 10:
            haigla = "Kuressaare Haigla"
        elif 11 <= haigla_kood <= 19:
            haigla = "Tartu Ülikooli Naistekliinik, Tartumaa, Tartu"
        elif 21 <= haigla_kood <= 220:
            haigla = "Ida-Tallinna Keskhaigla, Pelgulinna sünnitusmaja, Hiiumaa, Keila, Rapla haigla, Loksa haigla"
        elif 221 <= haigla_kood <= 270:
            haigla = "Ida-Viru Keskhaigla (Kohtla-Järve, endine Jõhvi)"
        elif 271 <= haigla_kood <= 370:
            haigla = "Maarjamõisa Kliinikum (Tartu), Jõgeva Haigla"
        elif 371 <= haigla_kood <= 420:
            haigla = "Narva Haigla"
        elif 421 <= haigla_kood <= 470:
            haigla = "Pärnu Haigla"
        elif 471 <= haigla_kood <= 490:
            haigla = "Pelgulinna Sünnitusmaja (Tallinn), Haapsalu haigla"
        elif 491 <= haigla_kood <= 520:
            haigla = "Järvamaa Haigla (Paide)"
        elif 521 <= haigla_kood <= 570:
            haigla = "Rakvere, Tapa haigla"
        elif 571 <= haigla_kood <= 600:
            haigla = "Valga Haigla"
        elif 601 <= haigla_kood <= 650:
            haigla = "Viljandi Haigla"
        elif 651 <= haigla_kood <= 700:
            haigla = "Lõuna-Eesti Haigla (Võru), Põlva Haigla"

        # Lisame õige koodi meeste või naiste listi
        if int(kood[0]) in (1, 3, 5):
            mehed.append(kood)
        else:
            sugu = 'Naine'
            naised.append(kood)

        # Näitame kasutajale isikukoodi andmeid
        print(f"See on {sugu}, tema sünnipäev on {paev}.{kuu}.{aasta} ja sünnikoht on {haigla}.")

    else:
        # Kui kontrollnumber ei klapi, lisame koodi valede listi
        print("Vale isikukood")
        arvud.append(kood)

# Paneme naiste ja meeste õiged koodid ühte listi
ikoodid = naised + mehed

# Teeme uue listi, kuhu lisame arvud numbritena
arvud_arvud = []

for arv in arvud:
    arvud_arvud.append(int(arv))

# Sorteerime arvud väiksemast suuremani
arvud_arvud.sort()

# Tühjendame vana listi, et lisada sinna sorteeritud arvud
arvud = []

for arv in arvud_arvud:
    # Muudame arvud tagasi sõnedeks
    arvud.append(str(arv))

# Leiame õigete isikukoodide arvu
oiged = len(ikoodid)

# Näitame programmi lõpus tulemusi ja statistikat
print("Õiged isikukoodid:", ikoodid)
print("Valed isikukoodid:", arvud)
print("Kontrollitud koode kokku:", kontrollitud)
print("Õige koodid:", oiged)
