def hitung_kubus(s):
    volume = s * s * s
    luas_permukaan = 6 * s * s
    return volume, luas_permukaan

try:
    sisi = float(input("Masukkan panjang sisi kubus: "))
    volume, luas = hitung_kubus(sisi)
    print("Volume kubus        :", volume)
    print("Luas permukaan kubus:", luas)
except ValueError:
    print("Masukkan angka saja.")
