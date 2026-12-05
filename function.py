# Fungsi adalah kumpulan instruksi bernama yang bisa digunakan kembali.


def sapa(nama):
    # Tampilkan sapaan secara langsung.
    print(f"Halo, {nama}!")
sapa("Budi")


def buat_sapaan(nama):
    # Kembalikan teks sapaan agar bisa disimpan atau digunakan lagi.
    return f"Halo, {nama}!"

nama = input("Masukkan nama kamu: ")
sapaan = buat_sapaan(nama)
print(sapaan)