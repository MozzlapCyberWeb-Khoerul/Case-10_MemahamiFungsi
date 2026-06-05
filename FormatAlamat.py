def format_alamat(jalan,  kota, provinsi, kode_pos):
   alamat = f"jalan: {jalan}, kota: {kota}, provinsi: {provinsi}({kode_pos})"
   return alamat

hasil = format_alamat("Sudirman No. 10", "Jakarta", "DKI Jakarta", "10220")
print(hasil) 