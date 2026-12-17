# Naskah Presentasi — Vigenère-36

**Tugas Besar Mata Kuliah Kriptografi**  
*Modifikasi Vigenère Cipher dengan Perluasan Alfabet Huruf dan Angka*  
Institut Teknologi Sumatera — Teknik Informatika — 2026

> Naskah ini ditulis untuk dibaca langsung saat presentasi. Teks dalam tanda kurung siku adalah **isyarat gerakan/penunjuk slide**, bukan untuk dibacakan.

---

## Pembagian Pembicara

| Pembicara | Peran | Slide |
|---|---|---|
| Raja Daffa Aprizza M. W. | Moderator | 1, 2, 15, 16 |
| Arief Fandi Satria | Pembicara | 3, 4, 5 |
| Rifqi Maalik Putra Afrian | Pembicara | 6, 7, 8 |
| Muhammad Riyan Daris | Pembicara | 9, 10, 11 |
| Pindo Kresno | Pembicara | 12, 13, 14 |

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

## Arief Fandi Satria — Pembicara

**Bagian slide:** 3, 4, 5

### Slide 3 — Kenapa Vigenère-36?

*Isyarat: Tunjuk kartu kuning “Angka Bocor” saat menyebut contoh NIM.*

Terima kasih, Daffa. Mari kita mulai dari masalahnya. Di era digital, pertukaran data berlangsung sangat cepat—tetapi justru karena itu, data menjadi rawan disadap. Di sinilah kriptografi berperan: kita menyamarkan pesan asli atau plainteks menjadi cipherteks. Nah, Vigenère Cipher klasik hanya bekerja pada 26 huruf, A sampai Z. Akibatnya, karakter angka 0 sampai 9 tidak ikut terenkripsi dan tetap terbaca. Coba lihat contoh di kartu kuning: plainteks “NIM 124140158” dengan kunci “ITERA”. Pada Vigenère klasik hasilnya “VBQ 124140158”—hurufnya berubah, tetapi angka NIM-nya tetap utuh dan bisa dibaca siapa saja. Bandingkan dengan Vigenère-36: hasilnya “V1Q I2CK8H1DR”, angkanya ikut tersamar. Jadi intinya, huruf aman, tetapi angka justru bocor. Dari masalah ini kami merumuskan pertanyaan penelitian.

### Slide 4 — Rumusan Masalah & Tujuan

*Isyarat: Tunjuk kolom kiri lalu kolom kanan saat memasangkan masalah dan tujuan.*

Ada tiga rumusan masalah yang kami ajukan. Pertama, bagaimana membuat Vigenère bisa mengenkripsi huruf sekaligus angka. Kedua, bagaimana merancang program Vigenère-36 dengan Python. Ketiga, apakah hasil enkripsi dapat dikembalikan dengan benar. Ketiga pertanyaan ini berpasangan langsung dengan tujuan di sebelah kanan: memperluas alfabet menjadi 36 simbol, mengimplementasikannya dalam bahasa Python, lalu menguji enkripsi–dekripsi dan menganalisis hasilnya. Perlu kami tegaskan, tugas ini tidak membuat algoritma baru dari nol. Kami tetap memakai prinsip Vigenère, hanya alfabetnya yang diperluas. Sebelum masuk ke solusi, kita perlu paham dulu teori dasarnya.

### Slide 5 — Kriptografi & Vigenère Cipher

*Isyarat: Tunjuk kotak kuning rumus saat membaca C = (P + K) mod 26.*

Kriptografi berasal dari kata Yunani kryptos yang berarti rahasia dan graphein yang berarti menulis. Jadi sederhananya, kriptografi adalah ilmu menjaga kerahasiaan pesan. Prosesnya ada dua: enkripsi mengubah plainteks menjadi cipherteks, dan dekripsi mengembalikannya. Karena kunci enkripsi dan dekripsi sama, Vigenère termasuk kriptografi simetris. Vigenère Cipher sendiri adalah cipher abjad-majemuk. Artinya, huruf yang sama pada plainteks bisa menghasilkan cipherteks yang berbeda, tergantung posisi kuncinya. Ini membuatnya lebih kuat daripada Caesar Cipher. Rumusnya C = (P + K) mod 26. Sebagai contoh, “THISPLAINTEXT” dengan kunci “SONY” menghasilkan “LVVQHZNGFHRVL”. Meski lebih kuat, Vigenère klasik tetap bisa dipecahkan dengan metode Kasiski dan analisis frekuensi. Nah, rumus ini hanya berlaku untuk 26 huruf—lalu di mana celahnya? Saya persilakan Rifqi untuk menjelaskan.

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
