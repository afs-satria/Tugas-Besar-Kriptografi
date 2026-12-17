# Tugas Besar Kriptografi — Vigenère-36

**Modifikasi Vigenère Cipher dengan Perluasan Alfabet Huruf dan Angka**

Institut Teknologi Sumatera · Program Studi Teknik Informatika · 2026

---

## 🔗 Lihat Slide

| Keperluan | Tautan |
|---|---|
| **Langsung tampil di browser** | **https://afs-satria.github.io/Tugas-Besar-Kriptografi/** |
| **Slide + naskah berdampingan per slide** | **https://afs-satria.github.io/Tugas-Besar-Kriptografi/Slide_Naskah.html** |
| Lihat PDF di GitHub | [Presentasi_Vigenere-36.pdf](Presentasi_Vigenere-36.pdf) |
| Unduh PPTX | [Presentasi_Vigenere-36.pptx](Presentasi_Vigenere-36.pptx) |
| Naskah presentasi (HTML) | [Naskah_Presentasi.html](Naskah_Presentasi.html) |
| Naskah presentasi (Markdown) | [Naskah_Presentasi.md](Naskah_Presentasi.md) |
| Laporan lengkap | [Laporan_Tugas_Besar.pdf](Laporan_Tugas_Besar.pdf) |
| Kode sumber | [vigenere36.py](vigenere36.py) |

> Catatan: GitHub Pages menampilkan slide PPTX melalui Office Online Viewer. Jika viewer gagal dimuat, gunakan tombol **Lihat PDF** atau tautan PDF di atas.

---

## 👥 Tim & Pembagian Presentasi

| Nama | NIM | Peran | Slide | Naskah |
|---|---|---|---|---|
| Raja Daffa Aprizza M. W. | 124140182 | Moderator | 1, 2, 15, 16 | [01_Raja_Daffa.md](naskah/01_Raja_Daffa.md) |
| Arief Fandi Satria | 124140020 | Pembicara | 3, 4, 5 | [02_Arief_Fandi_Satria.md](naskah/02_Arief_Fandi_Satria.md) |
| Rifqi Maalik Putra Afrian | 124140200 | Pembicara | 6, 7, 8 | [03_Rifqi_Maalik_Putra_Afrian.md](naskah/03_Rifqi_Maalik_Putra_Afrian.md) |
| Muhammad Riyan Daris | 124140146 | Pembicara | 9, 10, 11 | [04_Muhammad_Riyan_Daris.md](naskah/04_Muhammad_Riyan_Daris.md) |
| Pindo Kresno | 124140158 | Pembicara | 12, 13, 14 | [05_Pindo_Kresno.md](naskah/05_Pindo_Kresno.md) |

---

## 📝 Ringkasan

Vigenère Cipher klasik hanya mengenkripsi 26 huruf (A–Z), sehingga angka 0–9 lolos tanpa disamarkan. **Vigenère-36** memperluas alfabet menjadi 36 simbol (A–Z dan 0–9) dengan modulus 36:

- Enkripsi: `C = (P + K) mod 36`
- Dekripsi: `P = (C − K) mod 36`

Program Python berhasil mengimplementasikan enkripsi–dekripsi tersebut. Enam kasus uji dan 5000 pengujian acak semuanya mengembalikan cipherteks menjadi plainteks semula.

---

## 📁 Isi Repositori

| File | Keterangan |
|---|---|
| `Presentasi_Vigenere-36.pptx` | Slide presentasi final (16 slide, tema Neubrutalism) |
| `Presentasi_Vigenere-36.pdf` | Versi PDF untuk pratinjau cepat |
| `Naskah_Presentasi.md` / `.html` | Naskah narasi lengkap, dikelompokkan per pembicara dan per slide |
| `naskah/*.md` | Naskah terpisah per anggota (satu file untuk masing-masing pembicara) |
| `index.html` | Halaman GitHub Pages untuk menampilkan slide |
| `Slide_Naskah.html` + `slides/` | Halaman gabungan: gambar tiap slide + naskahnya berdampingan, bisa dinavigasi dengan tombol/keyboard |
| `vigenere36.py` | Kode sumber program Vigenère-36 |
| `Laporan_Tugas_Besar.pdf` | Laporan Tugas Besar lengkap |

---

## 🎤 Catatan Naskah

- Naskah narasi lengkap juga sudah tertanam di **Speaker Notes** setiap slide PPTX, sehingga bisa dibaca lewat **Presenter View** saat presentasi.
- Versi terpisah tersedia di [Naskah_Presentasi.md](Naskah_Presentasi.md) dan [Naskah_Presentasi.html](Naskah_Presentasi.html), dikelompokkan per pembicara.
- Setiap anggota juga punya file sendiri di folder [`naskah/`](naskah/) agar cukup membuka satu file berisi bagiannya saja.
- Teks *Isyarat* pada naskah adalah panduan gerakan/penunjuk slide, bukan untuk dibacakan.
