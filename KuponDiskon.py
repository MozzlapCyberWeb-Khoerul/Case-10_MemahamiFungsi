def cek_diskon(total_harga, jumlah_tiket, kode_kupon):
   if kode_kupon == "NONTONSERU" and jumlah_tiket >= 2:
      total_harga -= 15000
   return total_harga

print(cek_diskon(100000, 2, "NONTONSERU")) # Dapat Diskon
print(cek_diskon(100000, 1, "NONTONSERU")) # Tidak Dapat Diskon
print(cek_diskon(100000, 2, "SALAH"))     # Kupon Salah  