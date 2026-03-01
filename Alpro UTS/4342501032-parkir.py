plat = input("Input nomor plat: ")
jenis_kendaraan = input("Input jenis kendaraan(mobil/motor/truk/bajay): ")
waktu_parkir = int(input("Input waktu parkir (satuan menit): "))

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


if waktu_parkir > 60:
    total_biaya = (waktu_parkir / 60) * tarif_per_jam
    print(f"Total biaya dari plat {plat} adalah: Rp{total_biaya}")
else:
    print(f"Total biaya dari plat {plat} adalah: gratis")