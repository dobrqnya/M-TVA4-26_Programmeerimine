'''

Ülesanded
1. Juku
a) Programm küsib eesnime. Kui nimi on Juku, kuvatakse „Lähme Jukuga kinno!“, muidu teatatakse, et täna kinno ei minda.

Programm peab Juku ära tundma ka siis, kui nimi on kirjutatud suurtähtedega (JUKU) või väiketähtedega (juku).
Kui nimi on kirjutatud ainult suurtähtedega, lisa märkus „Ära karju, Juku!“.
Kasuta: lower(), isupper()

b) Kui kinno läheb Juku, küsi tema vanus ja otsusta, millist piletit on vaja osta:

Vanus
Pilet
alla 6
tasuta
6–14
lastepilet
15–65
täispilet
üle 65
sooduspilet
alla 0 või üle 100
viga andmetes
Kontrolli enne, kas sisestatud vanus on täisarv. Kui ei ole, kuva veateade.

Kasuta: isdigit(), if/elif/else

'''

#8

eesnimi = input("Sisesta oma eesnimi: ")
if eesnimi.lower() == 'juku': #"JUKU".lower() => "juku"
    print('Lähme Jukuga kinno!')
    if eesnimi.isupper():
        print("Ära karju, Juku!")
    #b) Kui kinno läheb Juku, küsi tema vanus ja otsusta, millist piletit on vaja osta:
    #Kontrolli enne, kas sisestatud vanus on täisarv. Kui ei ole, kuva veateade
    vanus = input("Sisesta oma vanus: ")
    if not vanus.isdigit():
        print("Palun sisesta kehtiv vanus täisarvuna.")
    else:
        vanus = int(vanus)
        '''
        alla 6 aastat tasuta
        6-14  lastepilet
        15-65 täispilet
        üle 65 sooduspilet
        alla 0 või üle 100 viga andmetes
        '''
        if vanus < 0 or vanus > 100:
            print("Viga andmetes : vanus peab olema vahemikus 0-100.")
        elif vanus < 6 :
            print("Sissepääs on tasuta")
        elif 6 <= vanus <= 14 :
            print("Sulle on vaja osta LASTEPILET")
        elif 15 <= vanus <= 65 :
            print("Sulle on vaja osta Täispilet")
        else :
            print("Sulle on vaja osta SOODUSPILET")



else:
    print("Täna kinno ei minda")

#9

'''
9. Pinginaabrid
Küsi kahe inimese nimed. Kontrolli, kas mõlemad nimed koosnevad ainult tähtedest. Kui jah, teata kasutajale, kas nad on täna pinginaabrid või mitte. Kui mõnes nimes on numbreid või muid märke, kuva veateade.

Otsusta ise, kuidas „pinginaabrid“ määratakse, näiteks juhuslikult või nimede algustähtede järgi.

Kasuta: isalpha(), capitalize()

'''
pinginaabrid = ['Mati', 'Kati', 'Juku']

eesnimi1 = input('Sisesta esimese inimese eesnimi: ')

eesnimi2 = input('Sisesta teise inimese eesnimi: ')

if eesnimi1.isalpha() and eesnimi2.isalpha():
    if eesnimi1.capitalize() in pinginaabrid and eesnimi2.capitalize() in pinginaabrid:
        print("Inimesed on täna pinginaabrid.")
    else:
        print("Inimesed ei ole täna pinginaabrid.")
else:
    print("Palun sisesta kehtivad nimed")


#10
'''
10. Remont
Küsi ristkülikukujulise toa pikkus ja laius ning arvuta põranda pindala.

Seejärel küsi, kas kasutaja soovib remonti teha. Kui vastus on jaatav, küsi ruutmeetri hind ja arvuta põranda vahetamise hind.

Lisaküsimus: kas kasutaja teeb remondi ise või kasutab professionaali abi? Professionaali puhul küsi ka töö hind ruutmeetri kohta ja arvuta remondi koguhind koos tööga.

Kasuta: float(), lower() (vastuse „Jah“, „JAH“, „jah“ äratundmiseks), round()
'''

try:
    pikkus = float(input("Sisesta  toa pikkus meetrites: "))
    laius = float(input("Sisesta toa laius meetrites: "))
    pindala = pikkus * laius
    print(f'Põranda pindala on {round(pindala, 2)} ruutmetrit.')
    soov = input("Kas soovid remonti teha? (jah/ei): ").lower()
    if soov == 'jah':
        try:
            rm_hind = float(input('Sisesta ruutmeetri hind: '))
            hind = pindala * rm_hind
            print(f'Põranda vahetamise hind on {round(hind, 2)} eurot.')
            abi = input('Kas soovid remonti teha ise või kasutada proffesionaali abi? (jah/ei)').lower()
            if abi == 'jah':
                try :
                    töö_hind = float(input("Sisesta töö hind ruutmetri kohta : "))
                    koguhind = hind + pindala * töö_hind
                    print(f"Remondi koguhind koos tööga on {round(koguhind, 2)} eurot. ")
                except ValueError:
                    print('Palun sisesta kehtiv ujuvkomaarv töö hinnaks')
            elif abi == "ei":
                print("Remonti teed ise.")
            else:
                print("Palun sisesta kas 'jah' või 'jah'.")


        except ValueError:
            print('')
    else:
        print('Remoti ei teha.')

except ValueError:
    print('Palun sisesta kehtiv ujuvkomaarv')

#1
'''
1. Allahindlus
Küsi toote alghind. Kui alghind on üle 700 euro, arvuta hind 30% soodustusega. Muul juhul jääb hind samaks. Kuva lõplik hind kahe komakohaga.
'''
alghind = float(input("Sisesta toote alghind: "))

if alghind > 700:
    alghind *= 0.7
    print(f'Toote hind soodustega on {round(alghind, 2)} eurot.')

else:
    print('Hind jääb samaks', alghind)

#4
'''
4. Temperatuur
Küsi toatemperatuur ja teata, kas see on üle 18 kraadi (soovitatav toasoojus talvel). Temperatuur võib olla ka negatiivne või kümnendarv, seega kontrolli sisendit try/except abil.

'''

try:
    toa_temperatuur = float(input("Sisesta toa temperatuur (Celcium) : "))

    if toa_temperatuur >= 18:
        print("Toatemperatuur on soovitatav talvel.")
    else:
        print("Toatemperatuur ei ole soovitatav talvel")
except ValueError:
    print("Kirjuta toatemperatuuri (Celciumis) arvuga")

#6
'''
6. Pikkus
Küsi inimese pikkus sentimeetrites ja teata, kas ta on lühike, keskmise pikkusega või pikk. Piirid pane ise paika ja kirjuta need programmi alguses kommentaarina.

'''

pikkus = float(input("Sisesta oma pikkus sentimeetrites: "))

# Alla 170 cm – lühike
# 170–185 cm – keskmise pikkusega
# Üle 185 cm – pikk

if pikkus < 170:
    print("Sa oled lühike")
elif pikkus <= 185:
    print("Sa oled keskmise pikkusega")
else:
    print("Sa oled pikk")

#7
'''
7. Pikkus ja sugu
Täienda ülesannet 6: küsi lisaks sugu. Meestele ja naistele kehtivad erinevad piirid. Tingimusplokid võivad olla üksteise sees.

Sugu võib sisestada mis tahes kujul (M, m, mees, MEES). Programm peab selle ära tundma.
Kui sugu on sisestatud valesti, kuva veateade.
Kasuta: pesastatud if-laused, lower()

'''
sugu = input("Sisesta oma sugu (M/N): ").lower()

if sugu == "m" or sugu == "mees":
    print("Sinu sugu on mees.")
elif sugu == "n" or sugu == "naine":
    print("Sinu sugu on naine.")
else:
    print("Palun sisesta kehtiv sugu (M/N).")

#19 M-koer tase 3
'''

19. M-Koer
Matemaatiline koer saab kaks arvu ja tehte (+ - * / ** // %), aga vastab haukudes: tulemus on nii mitu korda „auh“. Tsüklit pole vaja: "auh " * tulemus. Mõtle, mida koer teeb, kui tulemus on negatiivne või kümnendarv.

'''
try:
     arv1 = float(input("Esimene arv : "))
     arv2 = float(input("Teine arv : "))
     tehe = input("Sisesta tehe (+ , - , *, /, //, %,) : ")

     if tehe == '+':
         tulemus = arv1 + arv2
     elif tehe == '-':
         tulemus = arv1 - arv2
     elif tehe == '*':
         tulemus = arv1 * arv2
     elif tehe == '/':
         tulemus = arv1 / arv2
     elif tehe == '//':
         tulemus = arv1 // arv2
     elif tehe == '%':
         tulemus = arv1 % arv2
     else:
         print("Vale tehe, vali tehe nimikirjast")
         tulemus = None
     if tulemus != None:
         haukumised = max(0, int(tulemus))
         print(haukumised * "auh ")
except ValueError:
     print("Palun sisesta korrektne arv ja/või tehe")

#2 Müük tase 1
'''
2. Müük
Kasutaja sisestab toote hinna. Kui hind on kuni 10 eurot, saab ta 10% allahindlust, üle 10 euro maksvad tooted saavad 20% allahindlust. Kuva lõplik hind kahe komakohaga.

'''

try:
    toote_hind = float(input("Sisesta toote hind : "))
    if 0 < toote_hind <= 10:
        allahindlus = toote_hind * 0.1
        loplik_hind = toote_hind - allahindlus
        print('Hind: ', toote_hind, ' → ', f"Lõplik hind: {loplik_hind:.2f} €")
    elif toote_hind > 10:
        allahindlus = toote_hind * 0.2
        loplik_hind = toote_hind - allahindlus
        print('Hind: ', toote_hind, ' → ', f"Lõplik hind: {loplik_hind:.2f} €")
    else:
        print('Hind peab olema positiivne')
except ValueError:
    print("Sisesta õige hind")


