# Naskah Presentasi — Pindo Kresno

**Tugas Besar Mata Kuliah Kriptografi — Vigenère-36**  
Institut Teknologi Sumatera · Teknik Informatika · 2026

> Bacalah bagian *Narasi* secara langsung. Teks *Isyarat* adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.  
> Kembali ke [semua naskah](../Naskah_Presentasi.md) · [halaman slide](https://afs-satria.github.io/Tugas-Besar-Kriptografi/)

---

## Pindo Kresno — Pembicara

**Bagian slide:** 12, 13, 14

### Slide 12 — Enkripsi & Dekripsi

*Isyarat: Tunjuk panel terminal kiri (enkripsi), lalu panel kanan (dekripsi).*

Terima kasih, Riyan. Ini adalah demo saat program dijalankan. Di panel kiri, kita pilih menu 1 untuk enkripsi. Kita masukkan plainteks “KULIAH 2026” dengan kunci “31415”, dan program menghasilkan cipherteks “DLF95A TUT1”. Perhatikan dua hal: pertama, spasi antara KULIAH dan 2026 tetap di posisinya; kedua, angka 2026 ikut berubah, bukan hanya hurufnya. Di panel kanan, kita pilih menu 2 untuk dekripsi. Masukkan cipherteks yang sama dengan kunci yang sama, maka hasilnya kembali “KULIAH 2026”. Inilah yang disebut reversible: enkripsi lalu dekripsi dengan kunci benar selalu mengembalikan pesan asli. Tiga kotak di bawah merangkum: spasi tetap, angka ikut, dan hasil bisa dikembalikan. Selanjutnya kita bandingkan langsung dengan Vigenère klasik.

### Slide 13 — Klasik (26) vs Vigenère-36 (36)

*Isyarat: Bandingkan kotak merah (klasik) dengan kotak hijau (Vigenère-36).*

Di sini kita pakai input yang sama untuk kedua versi: teks “TUGASBESAR2026” dan kunci “KUNCI”. Vigenère klasik menghasilkan “DOTC ALYFCZ2026”. Kotak merah menunjukkan angka 2026 tidak berubah sama sekali, karena angka memang bukan bagian dari alfabet 26 huruf. Sementara Vigenère-36 menghasilkan “3ETC0LY5CZCKF8”—semua karakter, termasuk angka, ikut tersamar. Jadi kesimpulannya, dengan input yang sama, versi 36 menutup kebocoran yang ada di versi klasik. Kalau tadi hanya satu contoh, sekarang kami tunjukkan buktinya lewat pengujian.

### Slide 14 — Hasil Pengujian

*Isyarat: Tunjuk baris nomor 4 (1234567890) saat menekankan angka murni.*

Pengujian kami lakukan dengan enam kasus yang mewakili berbagai bentuk masukan. Ada teks huruf saja seperti VIGENERE36, angka saja seperti 1234567890, campuran seperti KULIAH 2026 dan NEGARA2026, teks panjang seperti TEKNIKINFORMATIKA, dan kalimat berspasi seperti RAHASIA NEGARA 1945. Semua baris berstatus berhasil: hasil dekripsi kembali ke plainteks awal. Perhatikan kasus nomor 4—isinya angka semua—ini membuktikan angka benar-benar diproses. Selain itu, kami juga menguji 5000 kombinasi acak, dan semuanya kembali ke bentuk semula. Sebagai catatan, kalau kuncinya salah, hasilnya berbeda dan tidak terbaca; contohnya “DLF95A TUT1” dengan kunci “99999” menghasilkan “EMGA6B UVU2”. Artinya keamanan tetap bergantung pada kerahasiaan kunci. Itu tadi hasil pengujian kami; saya kembalikan ke moderator.

---
