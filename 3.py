# PROGRAM mengecek nilai tugas (UTS dan UAS)

"""
Nama: Firdaus Akmal Budiman
Kelas: 1A
NIM: 2506828
"""

x = "=================================================="
print(f"{x}\nProgram mengecek nilai tugas (Tugas,UTS, dan UAS)\n{x}")

nama = str(input("Masukkan nama anda:"))
tugas = int(input("Masukkan nilai tugas anda:"))
UTS = int(input("Masukkan nilai UTS anda:"))
UAS = int(input("Masukkan nilai UAS anda:"))
rata_rata = float(tugas+UTS+UAS)/3

if rata_rata >= 70:
    if tugas < 60 or UTS < 60 or UAS < 60:
        print(f"Selamat {nama}, kamu lulus dengan remedial.")
    else:
        print(f"Selamat {nama}, kamu lulus tanpa remedial.")
elif rata_rata >= 50:
    print(f"{nama}, kamu tidak lulus, tapi boleh remedial.")
else:
    print(f"{nama}, kamu tidak lulus dan tidak boleh remedial.")



