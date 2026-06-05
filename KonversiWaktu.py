def konversi_menit(jumlah_episode, durasi_per_episode):
    total_menit = jumlah_episode * durasi_per_episode
    jam = total_menit //60
    menit_sisa = total_menit % 60
    return jam, menit_sisa

jam, menit = konversi_menit(8, 45) # 8 episode, 45 menit/episode
print(f"{jam} jam {menit} menit")