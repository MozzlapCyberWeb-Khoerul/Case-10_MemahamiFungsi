def estimasi_tiba(jarak_km, kondisi_cuaca):
    waktu = jarak_km * 3
    if kondisi_cuaca == "hujan":
      waktu += 10
    return waktu

print(estimasi_tiba(5, "cerah"))
print(estimasi_tiba(5, "hujan"))