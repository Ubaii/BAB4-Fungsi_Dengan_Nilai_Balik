def prima(n):
    if n < 2:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

n = int(input("Masukkan bilangan: "))
if prima(n):
    print(n, "adalah prima")
else:
    print(n, "bukan prima")