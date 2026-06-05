def buat_username(nama_lengkap, tahun_lahir):
    kata_pertama = nama_lengkap.split()[0].lower()
    dua_angka = str(tahun_lahir)[-2:]
    return kata_pertama + dua_angka

print(buat_username("Budi Santoso", 1998))
print(buat_username("Siti Junaedi", 2001))
