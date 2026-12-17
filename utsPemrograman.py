# Identitas Mahasiswa & Nama Toko
print("==================================================")
print("Nama Lengkap : Nurlatifa Lestari")
print("NIM          : 260305004")
print("Nama Toko    : TOKO JAM & AKSESORIS LATIFA")
print("==================================================")

# Data Transaksi (Sudah terisi otomatis)
pembeli       = "Nadia"
barang1       = "Jam Tangan"
harga1        = 189000.0
qty1          = 1

barang2       = "Jam Dinding"
harga2        = 150000.0
qty2          = 1

status_member = "ya"
uang_bayar    = 400000.0

# Proses Perhitungan (Murni Operator)
total1        = harga1 * qty1
total2        = harga2 * qty2
subtotal      = total1 + total2
ppn           = subtotal * 0.11
total_bayar   = subtotal + ppn
dapat_voucher = (total_bayar >= 100000) and (status_member.lower() == "ya")
kembalian     = int(uang_bayar - total_bayar)

# Pemecah Kembalian (Operator // dan %)
l50 = kembalian // 50000; s = kembalian % 50000
l20 = s // 20000;         s = s % 20000
l10 = s // 10000;         s = s % 10000
l5  = s // 5000;          s = s % 5000
l2  = s // 2000;          s = s % 2000
l1  = s // 1000;          s = s % 1000

# Output Struk Belanja
print(f"\nPembeli : {pembeli} | Member: {status_member}")
print(f"1. {barang1} ({qty1} x Rp{harga1:,.0f}) = Rp{total1:,.0f}")
print(f"2. {barang2} ({qty2} x Rp{harga2:,.0f}) = Rp{total2:,.0f}")
print("--------------------------------------------------")
print(f"Subtotal      : Rp{subtotal:,.0f}")
print(f"PPN (11%)     : Rp{ppn:,.0f}")
print(f"Total Bayar   : Rp{total_bayar:,.0f}")
print(f"Uang Bayar    : Rp{uang_bayar:,.0f}")
print(f"Kembalian     : Rp{kembalian:,.0f}")
print(f"Dapat Voucher : {dapat_voucher}")
print(f"Pecahan       : 50rb:{l50}, 20rb:{l20}, 10rb:{l10}, 5rb:{l5}, 2rb:{l2}, 1rb:{l1}, sisa:Rp{s:,.0f}")
print("==================================================")
