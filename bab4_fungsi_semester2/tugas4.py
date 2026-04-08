def konversi_suhu(tc):
    tf = (tc * 9/5) + 32
    tk = tc + 273.15
    return tf, tk


print("Konversi Suhu")
print("=" * 40)

try:
    c = float(input("Masukkan suhu (Celsius): "))
    f, k = konversi_suhu(c)
    
    print("\nHasil:")
    print(f"Celsius : {c}")
    print(f"Fahrenheit : {f:.1f}")
    print(f"Kelvin : {k:.1f}")
    
except ValueError:
    print("Input tidak valid!")

