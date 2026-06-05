def hitung_poin_belanja(total_transaksi, status_member):
   if status_member == False:
      return 0
   poin = total_transaksi // 20000
   return poin

print(hitung_poin_belanja(100000, True)) # 5 Poin
print(hitung_poin_belanja(55000, True)) # 2 Poin 
print(hitung_poin_belanja(100000, False)) # 0 Poin