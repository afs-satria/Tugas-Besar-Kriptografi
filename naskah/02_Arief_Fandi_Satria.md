# Naskah Presentasi — Arief Fandi Satria

**Tugas Besar Mata Kuliah Kriptografi — Vigenère-36**  
Institut Teknologi Sumatera · Teknik Informatika · 2026

> Bacalah bagian *Narasi* secara langsung. Teks *Isyarat* adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.  
> Kembali ke [semua naskah](../Naskah_Presentasi.md) · [halaman slide](https://afs-satria.github.io/Tugas-Besar-Kriptografi/)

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
