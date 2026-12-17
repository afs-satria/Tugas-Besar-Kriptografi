# ============================================================
#  VIGENERE-36  : Modifikasi Vigenere Cipher
#  Alfabet diperluas = 26 huruf (A-Z) + 10 angka (0-9) = 36 simbol
#  Tugas Besar Kriptografi - ITERA 2026/2027
# ============================================================
#
#  Perbedaan dengan Vigenere klasik:
#    - Vigenere klasik : alfabet 26 huruf, modulus 26
#    - Vigenere-36     : alfabet 36 simbol (huruf + angka), modulus 36
#
#  Rumus:
#    Enkripsi : C = (P + K) mod 36
#    Dekripsi : P = (C - K) mod 36
#
#  Cara menjalankan:
#    python vigenere36.py
# ============================================================

ALPHABET = "ABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789"  # 36 simbol
MOD = len(ALPHABET)                                 # = 36
INDEX = {ch: i for i, ch in enumerate(ALPHABET)}    # simbol -> nilai


def bersihkan(teks):
    """Ubah ke huruf besar. Karakter di luar alfabet dibiarkan apa adanya."""
    return teks.upper()


def _nilai(ch):
    """Kembalikan nilai numerik sebuah simbol (0-35)."""
    return INDEX[ch]


def vigenere36(teks, kunci, mode="encrypt"):
    """
    Enkripsi / dekripsi Vigenere-36.

    teks  : string pesan (spasi & tanda baca tetap dipertahankan)
    kunci : string kunci (boleh huruf dan/atau angka)
    mode  : "encrypt" atau "decrypt"

    Indeks kunci HANYA maju saat menemui simbol yang valid,
    sehingga spasi/tanda baca tidak "memakan" kunci.
    """
    teks = bersihkan(teks)
    # Buang karakter kunci yang tidak ada di alfabet (spasi, tanda baca, dll.)
    kunci = "".join(c for c in bersihkan(kunci) if c in INDEX)

    if not kunci:
        raise ValueError("Kunci tidak boleh kosong / harus berisi huruf atau angka.")

    hasil = []
    j = 0  # posisi kunci
    for ch in teks:
        if ch in INDEX:                       # simbol valid -> proses
            p = _nilai(ch)
            k = _nilai(kunci[j % len(kunci)])
            if mode == "encrypt":
                c = (p + k) % MOD
            elif mode == "decrypt":
                c = (p - k) % MOD
            else:
                raise ValueError("mode harus 'encrypt' atau 'decrypt'")
            hasil.append(ALPHABET[c])
            j += 1
        else:                                  # spasi/tanda baca -> lewati
            hasil.append(ch)
    return "".join(hasil)


def enkripsi(teks, kunci):
    """Wrapper enkripsi."""
    return vigenere36(teks, kunci, "encrypt")


def dekripsi(teks, kunci):
    """Wrapper dekripsi."""
    return vigenere36(teks, kunci, "decrypt")


# ----------- Vigenere KLASIK (26 huruf) sebagai pembanding -----------
ALPHABET26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def vigenere_klasik(teks, kunci):
    """Vigenere standar (26 huruf). Angka TIDAK dienkripsi."""
    teks, kunci = teks.upper(), kunci.upper()
    kunci = "".join(c for c in kunci if c in ALPHABET26)
    if not kunci:
        raise ValueError("Kunci harus mengandung setidaknya satu huruf.")
    hasil = []
    j = 0
    for ch in teks:
        if ch in ALPHABET26:
            p = ALPHABET26.index(ch)
            k = ALPHABET26.index(kunci[j % len(kunci)])
            hasil.append(ALPHABET26[(p + k) % 26])
            j += 1
        else:
            hasil.append(ch)
    return "".join(hasil)


# ============================ TAMPILAN ============================

def garis():
    print("=" * 52)


def menu():
    garis()
    print("        VIGENERE-36 CIPHER")
    print("   Modifikasi Vigenere (Huruf + Angka)")
    garis()
    print("  1. Enkripsi")
    print("  2. Dekripsi")
    print("  3. Bandingkan dengan Vigenere klasik")
    print("  4. Keluar")
    garis()


def aksi_enkripsi():
    print()
    plain = input("Masukkan plainteks : ")
    if not plain.strip():
        print("[!] Plainteks tidak boleh kosong.")
        return
    kunci = input("Masukkan kunci     : ")
    if not kunci.strip():
        print("[!] Kunci tidak boleh kosong.")
        return
    try:
        hasil = enkripsi(plain, kunci)
    except ValueError as e:
        print(f"[!] {e}")
        return
    print("-" * 52)
    print(f"Plainteks  : {plain.upper()}")
    print(f"Kunci      : {kunci.upper()}")
    print(f"Cipherteks : {hasil}")
    print("-" * 52)


def aksi_dekripsi():
    print()
    cipher = input("Masukkan cipherteks : ")
    if not cipher.strip():
        print("[!] Cipherteks tidak boleh kosong.")
        return
    kunci = input("Masukkan kunci      : ")
    if not kunci.strip():
        print("[!] Kunci tidak boleh kosong.")
        return
    try:
        hasil = dekripsi(cipher, kunci)
    except ValueError as e:
        print(f"[!] {e}")
        return
    print("-" * 52)
    print(f"Cipherteks : {cipher.upper()}")
    print(f"Kunci      : {kunci.upper()}")
    print(f"Plainteks  : {hasil}")
    print("-" * 52)


def aksi_banding():
    print()
    teks = input("Masukkan teks : ")
    kunci = input("Masukkan kunci: ")
    if not teks.strip() or not kunci.strip():
        print("[!] Teks dan kunci tidak boleh kosong.")
        return
    try:
        hasil_klasik = vigenere_klasik(teks, kunci)
        hasil_36 = enkripsi(teks, kunci)
    except ValueError as e:
        print(f"[!] {e}")
        return
    print("-" * 52)
    print(f"Teks asli              : {teks.upper()}")
    print(f"Vigenere klasik (26)   : {hasil_klasik}")
    print(f"Vigenere-36     (36)   : {hasil_36}")
    print("(Perhatikan: pada versi klasik, angka tidak terenkripsi)")
    print("-" * 52)


def main():
    try:
        while True:
            menu()
            pilihan = input("Pilih menu [1-4]: ").strip()
            if pilihan == "1":
                aksi_enkripsi()
            elif pilihan == "2":
                aksi_dekripsi()
            elif pilihan == "3":
                aksi_banding()
            elif pilihan == "4":
                print("Terima kasih. Program selesai.")
                break
            else:
                print("[!] Pilihan tidak valid, masukkan 1-4.")
            print()  # baris kosong antar iterasi
    except (KeyboardInterrupt, EOFError):
        print("\nProgram dihentikan.")


if __name__ == "__main__":
    main()
