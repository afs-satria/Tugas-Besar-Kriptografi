# Naskah Presentasi — Raja Daffa Aprizza M. W.

**Tugas Besar Mata Kuliah Kriptografi — Vigenère-36**  
Institut Teknologi Sumatera · Teknik Informatika · 2026

> Bacalah bagian *Narasi* secara langsung. Teks *Isyarat* adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.  
> Kembali ke [semua naskah](../Naskah_Presentasi.md) · [halaman slide](https://afs-satria.github.io/Tugas-Besar-Kriptografi/)

---

## Raja Daffa Aprizza M. W. — Moderator

**Bagian slide:** 1, 2, 15, 16

### Slide 1 — Vigenère-36 (Sampul)

*Isyarat: Berdiri di tengah, tersenyum, dan sapa audiens sebelum memulai.*

Selamat pagi, Bapak/Ibu dosen dan teman-teman. Perkenalkan, kami dari kelompok Vigenère-36. Pada presentasi kali ini, kami akan membahas Tugas Besar mata kuliah Kriptografi dengan judul “Vigenère-36: Modifikasi Vigenère Cipher dengan Perluasan Alfabet Huruf dan Angka”. Anggota kelompok kami ada lima: saya Raja Daffa sebagai moderator, lalu Arief Fandi Satria, Rifqi Maalik Putra Afrian, Muhammad Riyan Daris, dan Pindo Kresno. Secara singkat, judul ini berarti kami memodifikasi Vigenère Cipher—salah satu cipher klasik—dengan memperluas alfabetnya menjadi 36 simbol, yaitu 26 huruf dan 10 angka. Nanti kita akan melihat masalahnya, solusinya, cara kerja programnya, sampai hasil pengujiannya. Langsung saja, berikut agenda presentasi kami.

### Slide 2 — Agenda

*Isyarat: Tunjuk kartu-kartu agenda; sebut bahwa kartu bisa diklik.*

Presentasi ini terbagi menjadi enam bagian. Pertama, pendahuluan: latar belakang, rumusan masalah, dan tujuan. Kedua, landasan teori tentang kriptografi dan Vigenère Cipher. Ketiga, solusi Vigenère-36, yaitu alfabet 36 simbol dan perubahan rumusnya. Keempat, algoritma dan implementasi kode. Kelima, hasil pengujian, mulai dari demo sampai tabel uji. Dan terakhir, kesimpulan serta saran. Slide ini juga interaktif: kartu-kartu di sini bisa diklik untuk langsung menuju bagian tertentu, dan tombol Menu di setiap slide bisa membawa kita kembali ke agenda ini. Baik, kita mulai dari pendahuluan. Saya persilakan Arief untuk memaparkan bagian pertama.

### Slide 15 — Kesimpulan

*Isyarat: Bacakan lima kartu berurutan; beri jeda singkat di tiap poin.*

Terima kasih, Pindo. Dari seluruh penjelasan dan pengujian, ada lima kesimpulan yang bisa kami ambil. Pertama, Vigenère bisa dimodifikasi dengan memperluas alfabet menjadi 36 simbol, sehingga huruf dan angka sama-sama terenkripsi. Kedua, perubahan utamanya ada pada modulus, dari 26 menjadi 36, dengan rumus C = (P + K) mod 36 dan P = (C − K) mod 36. Ketiga, program berhasil diimplementasikan dalam Python dan berjalan dengan benar. Keempat, hasil pengujian kuat: enam kasus uji dan 5000 pengujian acak semuanya kembali ke plainteks semula. Kelima, Vigenère-36 lebih terlindungi daripada Vigenère klasik karena angka tidak lagi bocor. Jadi, modifikasi ini sederhana secara konsep, tetapi langsung menutup celah yang nyata.

### Slide 16 — Saran & Pengembangan

*Isyarat: Buka tangan saat mengucapkan terima kasih, lalu buka sesi tanya jawab.*

Sebagai penutup, kami punya empat saran pengembangan. Pertama, tambah karakter seperti huruf kecil, simbol, dan tanda baca agar mendekati seluruh isi keyboard. Kedua, perkuat skema kunci dengan kunci yang lebih panjang, kunci yang berubah tiap perulangan, atau pembangkit kunci acak. Ketiga, kembangkan menjadi aplikasi berbasis GUI agar lebih mudah digunakan. Keempat, lakukan analisis keamanan lanjutan seperti uji frekuensi dan uji entropi. Kami sadar Vigenère-36 tetap cipher klasik sehingga bukan pengganti enkripsi modern, tetapi modifikasi ini menunjukkan bagaimana celah sederhana bisa ditutup. Terima kasih atas perhatian Bapak/Ibu dan teman-teman. Kami membuka sesi tanya jawab—jika ada pertanyaan, silakan disampaikan.

---
