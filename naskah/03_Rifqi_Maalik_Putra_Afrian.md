# Naskah Presentasi — Rifqi Maalik Putra Afrian

**Tugas Besar Mata Kuliah Kriptografi — Vigenère-36**  
Institut Teknologi Sumatera · Teknik Informatika · 2026

> Bacalah bagian *Narasi* secara langsung. Teks *Isyarat* adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.  
> Kembali ke [semua naskah](../Naskah_Presentasi.md) · [halaman slide](https://afs-satria.github.io/Tugas-Besar-Kriptografi/)

---

## Rifqi Maalik Putra Afrian — Pembicara

**Bagian slide:** 6, 7, 8

### Slide 6 — Celah pada Vigenère Klasik

*Isyarat: Sorot kotak “2026” di kanan saat menyebut angka yang tidak berubah.*

Terima kasih, Arief. Di slide ini kami tunjukkan celahnya secara konkret. Kita pakai teks “TUGAS BESAR 2026” dengan kunci “KUNCI”. Perhatikan hasil Vigenère klasik di kotak pink: “DOTC ALYFCZ”, lalu angka 2026 di kotak putih. Angka 2026 sama sekali tidak berubah—tetap terbaca. Padahal angka seperti tahun, NIM, atau nomor telepon sering menyimpan informasi penting. Jadi ada dua dampak. Pertama, informasi bocor: angka bisa dibaca tanpa perlu tahu kuncinya. Kedua, ruang kuncinya kecil: karena alfabetnya hanya 26 simbol, variasi cipherteks lebih sedikit dan lebih mudah dianalisis. Bukan berarti Vigenère itu buruk, tetapi ada celah yang bisa ditutup. Solusi yang kami usulkan adalah Vigenère-36.

### Slide 7 — Vigenère-36: Alfabet Diperluas

*Isyarat: Tunjuk baris kotak kuning (angka 0–9) saat menyebut simbol baru.*

Ini dia inti solusi kami: memperluas alfabet menjadi 36 simbol—26 huruf A sampai Z ditambah 10 angka 0 sampai 9. Setiap simbol sekarang punya nilai numerik. Huruf A bernilai 0 sampai Z bernilai 25, lalu angka 0 bernilai 26 sampai 9 bernilai 35. Perhatikan kotak kuning: itu adalah simbol-simbol baru yang sebelumnya tidak ikut diproses. Contoh cepat, huruf K bernilai 10, dan angka 2 bernilai 28. Karena semua simbol sudah punya nilai, angka bisa diperlakukan sama seperti huruf dalam perhitungan. Satu aturan tambahan: spasi dan tanda baca tidak dienkripsi, posisinya tetap dipertahankan, dan tidak memakai posisi kunci. Ini penting supaya proses enkripsi dan dekripsi tetap konsisten. Karena alfabetnya sekarang 36, modulus rumusnya juga harus berubah.

### Slide 8 — Modulus Berubah: 26 → 36

*Isyarat: Tunjuk rumus di panel cyan dan contoh hitung di kotak kuning.*

Tepat sekali—di sinilah perubahan rumusnya. Versi klasik memakai modulus 26: C = (P + K) mod 26 untuk enkripsi, dan P = (C − K) mod 26 untuk dekripsi. Pada Vigenère-36, karena alfabetnya 36 simbol, semua perhitungan dilakukan dalam rentang 0 sampai 35, sehingga modulusnya menjadi 36: C = (P + K) mod 36 dan P = (C − K) mod 36. Di sini P adalah nilai plainteks, K nilai kunci, dan C nilai cipherteks. Contoh hitungnya: 13 ditambah 8 sama dengan 21, maka huruf ke-21 adalah V. Untuk dekripsi, 8 dikurangi 19 hasilnya negatif, tetapi dengan modulo 36 hasilnya 25, yaitu Z. Jadi nilai negatif pun tetap aman dan selalu berada di rentang 0–35. Rumus ini yang kami tuangkan ke dalam algoritma. Saya persilakan Riyan untuk melanjutkan.

---
