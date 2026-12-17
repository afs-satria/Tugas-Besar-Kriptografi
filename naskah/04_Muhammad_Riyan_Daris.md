# Naskah Presentasi — Muhammad Riyan Daris

**Tugas Besar Mata Kuliah Kriptografi — Vigenère-36**  
Institut Teknologi Sumatera · Teknik Informatika · 2026

> Bacalah bagian *Narasi* secara langsung. Teks *Isyarat* adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.  
> Kembali ke [semua naskah](../Naskah_Presentasi.md) · [halaman slide](https://afs-satria.github.io/Tugas-Besar-Kriptografi/)

---

## Muhammad Riyan Daris — Pembicara

**Bagian slide:** 9, 10, 11

### Slide 9 — Alur Algoritma Vigenère-36

*Isyarat: Ikuti kartu 1–4 dari kiri ke kanan, lalu tunjuk pseudocode.*

Terima kasih, Rifqi. Alur algoritma Vigenère-36 terdiri dari empat tahap. Pertama masukan: teks, kunci, dan mode—enkripsi atau dekripsi. Kedua praproses: semua huruf dijadikan huruf besar, lalu kunci disaring agar hanya berisi simbol yang ada di alfabet 36. Ketiga proses: untuk setiap karakter, ambil nilai plainteks dan nilai kunci, lalu hitung (P + K) mod 36 untuk enkripsi atau (P − K) mod 36 untuk dekripsi. Keempat keluaran: gabungkan semua hasil menjadi satu teks. Bagian yang perlu diperhatikan ada di pseudocode: variabel j adalah posisi kunci. Nilai j hanya bertambah ketika karakter yang diproses adalah simbol valid—huruf atau angka. Jadi spasi dan tanda baca tidak memakan posisi kunci. Analoginya, kunci seperti penunjuk yang hanya bergerak saat ada huruf atau angka, dan berhenti saat bertemu spasi. Pseudocode ini kami terjemahkan menjadi program Python.

### Slide 10 — Struktur Program (vigenere36.py)

*Isyarat: Tunjuk panel kiri “Lapisan Logika” lalu panel kanan “Lapisan Tampilan”.*

Program kami bagi menjadi dua lapisan agar rapi dan mudah dipakai ulang. Lapisan pertama adalah lapisan logika, yaitu mesin cipher-nya. Isinya: fungsi bersihkan untuk mengubah teks menjadi huruf besar, _nilai untuk mengambil nilai simbol, vigenere36 sebagai fungsi inti, enkripsi dan dekripsi sebagai pembungkus, serta vigenere_klasik sebagai pembanding versi 26 huruf. Lapisan kedua adalah lapisan tampilan yang mengurus antarmuka: menu, aksi enkripsi, aksi dekripsi, aksi perbandingan, main, dan validasi input. Dengan pemisahan ini, mesin cipher bisa diuji atau dipakai ulang tanpa harus lewat menu. Validasi input juga penting: program menolak teks atau kunci yang kosong supaya tidak berhenti karena error. Sekarang kita lihat bagian kode yang paling penting.

### Slide 11 — Bagian Penting Kode

*Isyarat: Tunjuk dua baris rumus yang diberi warna berbeda (hijau dan kuning).*

Ada dua potongan kode yang paling menentukan. Pertama, definisi alfabet. ALPHABET berisi 36 karakter: A sampai Z lalu 0 sampai 9. MOD dihitung otomatis dari panjang alfabet, hasilnya 36. Lalu INDEX, sebuah kamus yang memetakan setiap simbol ke nilainya. Misalnya INDEX['K'] bernilai 10 dan INDEX['2'] bernilai 28. Kedua, inti proses di dalam loop. Untuk setiap karakter, p diambil dari nilai karakter, k diambil dari nilai kunci pada posisi j, dan kunci diulang memakai j modulo panjang kunci. Baris (p + k) mod MOD dipakai untuk enkripsi, sedangkan (p - k) mod MOD untuk dekripsi. Setelah itu hasil.append(ALPHABET[c]) mengubah nilai kembali menjadi simbol, dan j += 1 memajukan posisi kunci—hanya untuk simbol valid. Dua baris rumus ini adalah jantung seluruh program. Mari kita lihat hasilnya saat program dijalankan. Saya persilakan Pindo.

---
