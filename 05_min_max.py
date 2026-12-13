try:
    n = int(input("Butun sonlar sonini kiriting (N): "))
except ValueError:
    print("Xato: N musbat butun son bo‘lishi kerak.")
    raise SystemExit(1)

if n <= 0:
    print("Xato: N kamida 1 bo‘lishi kerak.")
    raise SystemExit(1)

sonlar = []
for indeks in range(1, n + 1):
    try:
        sonlar.append(int(input(f"{indeks}-sonni kiriting: ")))
    except ValueError:
        print("Xato: butun son kiriting.")
        raise SystemExit(1)

print(f"Eng kichik son: {min(sonlar)}")
print(f"Eng katta son: {max(sonlar)}")
