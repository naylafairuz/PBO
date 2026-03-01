with open("koleksi-bilangan.txt", "r") as bilangan:
    data = bilangan.readlines()

bil_ganjil = []

for n in data:
    n = n.strip()
    if n:
        angka = int(n)
        if angka % 2 != 0:
            bil_ganjil.append(angka)

if bil_ganjil:
    terkecil = min(bil_ganjil)
    print(f"{terkecil} adalah bilangan ganjil terkecil dari koleksi bilangan")
else: print("Tidak ada bilangan ganjil.")