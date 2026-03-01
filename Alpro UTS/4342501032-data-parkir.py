plat = input("Input nomor plat: ")
jenis_kendaraan = input("Input jenis kendaraan(mobil/motor/truk/bajay): ")
waktu_parkir = int(input("Input waktu parkir (satuan menit): "))

with open("data-parkir.txt", "a") as doc:

    if jenis_kendaraan == "mobil":
        tarif_per_jam = 3000
    elif jenis_kendaraan == "motor":
        tarif_per_jam = 1000
    elif jenis_kendaraan == "truk":
        tarif_per_jam = 5000
    elif jenis_kendaraan == "bajay":
        tarif_per_jam = 500
    else:
        print("Kendaraan tidak diketahui.")


    if waktu_parkir > 10:
        total_biaya = (waktu_parkir / 60) * tarif_per_jam
        print(f"Total biaya dari plat {plat} adalah: Rp{total_biaya}")
        doc.write(f"{plat} {jenis_kendaraan} Rp{total_biaya}\n")

    else:
        print(f"Total biaya dari plat {plat} adalah: gratis")
        doc.write(f"{plat} {jenis_kendaraan} Rp. Gratis\n")