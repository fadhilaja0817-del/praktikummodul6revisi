jumlah_pagar = 0
jumlah_bintang = 0
hasil = ""

kode_shikamaru = input()
kode_musuh = input()

if len(kode_shikamaru) != len(kode_musuh):
    print("Panjang kalimat berbeda, pesan palsu")
    exit()

for i in range(len(kode_shikamaru)):
    if kode_shikamaru[i] == ' ' and kode_musuh[i] == ' ':
        hasil += ' '
    elif kode_musuh[i] == kode_shikamaru[i]:
        hasil += '*'
        jumlah_bintang += 1
    else:
        hasil += '#'
        jumlah_pagar += 1

print(hasil)
print(f"* = {jumlah_bintang}")
print(f"# = {jumlah_pagar}")
if jumlah_bintang >= jumlah_pagar:
    print("Pesan Asli")
else:
    print("Pesan Palsu")