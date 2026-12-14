# Variant 2 Jänesed
n = int(input("Sisesta arv (1-9): "))
for i in range(n):
    print("(\\_/)")
    print("(o o)")
    print("/ | \\*")
    print()

# 2 Arvuta arvude summa vahemikus 0 kuni L (kaasa arvatud).
# Näide: 0 + 1 + 2 + 3 + … + 14.

L = int(input("Sisesta arv : "))
summa = 0
for i in range(1, L + 1):
    summa += i
print(f"Arvude summa on :", summa)

# 3 Programm genereerib juhusliku täisarvu vahemikus 0–100. Kasutaja peab selle ära arvama kuni 10 katsega. Pärast iga vale katset ütleb programm, kas otsitav arv on suurem või väiksem. Kui kasutaja 10 katsega ära ei arva, kuvatakse õige vastus.

from random import randint
arv = randint(0, 100)
counter = 0
for i in range(10):
    number = int(input("Pakkuge õige arv : "))
    if number < arv:
        counter += 1
        print("Õige arv on suurem, proovige uuesti ")
    elif number > arv:
        counter += 1
        print("Õige arv on väiksem, proovige uuesti")
    else:
        counter += 1
        print("Arv on ära arvatud")
        print(f"Arvasid ära {counter} katsega!")
        break
else:
    print("Õige arv on :", arv)

# 4 Moodusta sisestatud arvust ümberpööratud arv ja kuva see.

num = int(input("Sisesta number : "))
umberpooratud = ""
while num != 0:
    last_digit = num % 10
    umberpooratud += str(last_digit)
    num //= 10
print(f"Ümberpööratud number on : {umberpooratud}")

# 5 Leia sisestatud täisarvu numbrite summa ja korrutis.

nums = int(input("Sisesta arv : "))
summa = 0
korrutis = 1
while nums != 0:
    last = nums % 10
    summa += last
    korrutis *= last
    nums //= 10
print(f"Arvude summa on {summa} ja arvude korrutis on {korrutis}")