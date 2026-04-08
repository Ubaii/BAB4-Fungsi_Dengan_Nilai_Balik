def hitung_lingkaran(r):
    pi = 3.14
    luas = pi * r * r
    keliling = 2 * pi * r
    return luas, keliling

try:
    radius = float(input("Masukkan jari-jari lingkaran: "))
    luas, keliling = hitung_lingkaran(radius)
    print("Luas lingkaran   :", luas)
    print("Keliling lingkaran:", keliling)
except ValueError:
    print("Masukkan angka saja.")
