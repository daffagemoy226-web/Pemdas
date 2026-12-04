# Tugas 7: Program Login
username = input("Username: ")
password = input("Password: ")

if username == "admin":
    if password == "admin123":
        print("Selamat datang, Admin")
    else:
        print("Password salah")
elif username == "mhs":
    if password == "mahasiswa123":
        print("Selamat datang, Mahasiswa")
    else:
        print("Password salah")
else:
    print("Username tidak terdaftar")
