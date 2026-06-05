def hitung_gaji_lembur(gaji_pokok, total_jam_kerja):
   if total_jam_kerja > 40:
      jam_lembur = total_jam_kerja - 40
      uang_lembur = jam_lembur * 50000
      total_gaji = gaji_pokok + uang_lembur
   else:
      total_gaji = gaji_pokok
   return total_gaji

print(hitung_gaji_lembur(3000000, 45)) # Lembur 5 Jam
print(hitung_gaji_lembur(3000000, 40)) # Tidak Lembur    