def validasi_tweet(teks_input):
   if len(teks_input) <= 140:
      return teks_input
   else:
      return teks_input[:140] + "..."
   

print(validasi_tweet("Hallo!"))
print(validasi_tweet("A" * 150))