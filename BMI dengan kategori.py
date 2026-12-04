# Tantangan: BMI dengan Kategori
berat = float(input("Berat (kg): "))
tinggi = float(input("Tinggi (cm): "))

bmi = berat / (tinggi / 100) ** 2

if bmi < 18.5:
    kategori = "Kurus"
elif bmi < 25:
    kategori = "Normal"
elif bmi < 30:
    kategori = "Gemuk"
else:
    kategori = "Obesitas"

print(f"BMI kamu: {bmi:.2f} ({kategori})")
