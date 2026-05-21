# Catatan Belajar Portfolio Pribadi

File utama yang kamu pakai:

- `awalannya.html`: isi website portfolio.
- `polesan.css`: tampilan website seperti warna, layout, jarak, dan ukuran.
- `pemanis.py`: server lokal Python.

## Cara membuka website

Kalau Python belum aktif di laptop:

1. Klik kanan file `awalannya.html`.
2. Pilih buka dengan browser, misalnya Chrome atau Edge.

Kalau Python sudah terpasang:

1. Buka terminal di folder ini.
2. Jalankan:

```powershell
python pemanis.py
```

3. Buka browser ke:

```text
http://127.0.0.1:8000
```

## Yang harus kamu ganti di `awalannya.html`

### 1. Ganti nama kamu

Cari tulisan:

```html
Ganti Dengan Namamu
```

Ganti semua dengan nama kamu.

Contoh:

```html
Rafi Pratama
```

Bagian ini muncul di judul browser, navbar, hero, data singkat, dan footer.

### 2. Masukkan foto kamu

Cari bagian ini:

```html
<img
    class="profile-photo"
    src="foto-profil.jpg"
    alt="Foto profil Ganti Dengan Namamu"
>
```

Cara paling mudah:

1. Masukkan foto kamu ke folder yang sama dengan `awalannya.html`.
2. Ubah nama fotonya menjadi `foto-profil.jpg`.
3. Kalau nama file fotomu beda, ganti isi `src`.

Contoh kalau nama fotonya `aku.png`:

```html
src="aku.png"
```

`alt` adalah teks cadangan untuk menjelaskan gambar. Ganti juga namanya.

Contoh:

```html
alt="Foto profil Rafi Pratama"
```

### 3. Masukkan email kamu

Cari:

```html
mailto:emailkamu@example.com
```

Ganti dengan email kamu.

Contoh:

```html
mailto:rafi@email.com
```

Ada dua bagian email di file HTML:

- Tombol `Email Aku` di bagian atas.
- Tombol `Email` di bagian kontak.

Ganti dua-duanya supaya konsisten.

### 4. Masukkan link kampus kamu

Cari:

```html
https://link-kampus-kamu.com
```

Ganti dengan link website kampusmu.

Contoh:

```html
https://www.ui.ac.id
```

Lalu cari:

```html
Nama Kampus Kamu
```

Ganti dengan nama kampusmu.

Contoh:

```html
Universitas Indonesia
```

Jangan lupa juga bagian Data Singkat:

```html
<p><strong>Kampus:</strong> Ganti Dengan Nama Kampusmu</p>
```

### 5. Masukkan LinkedIn kamu

Cari:

```html
https://www.linkedin.com/in/username-linkedin-kamu
```

Ganti dengan link profil LinkedIn kamu.

Contoh:

```html
https://www.linkedin.com/in/rafipratama
```

Kalau belum punya LinkedIn, kamu boleh ganti tombolnya jadi Instagram atau GitHub.

Contoh GitHub:

```html
<a class="button secondary" href="https://github.com/usernamekamu" target="_blank" rel="noopener">GitHub</a>
```

### 6. Ganti jurusan dan minat

Cari:

```html
<p><strong>Jurusan:</strong> Ganti Dengan Jurusanmu</p>
<p><strong>Minat:</strong> Web Development, UI Design, Python</p>
```

Ganti sesuai diri kamu.

Contoh:

```html
<p><strong>Jurusan:</strong> Teknik Informatika</p>
<p><strong>Minat:</strong> Web Development, Data, dan Desain UI</p>
```

## Bagian yang bagus untuk kamu isi sendiri

### Tentang Aku

Cari bagian:

```html
<section id="tentang" class="section two-column">
```

Isi dengan cerita singkat:

- Kamu siapa.
- Kamu kuliah di mana.
- Kamu sedang belajar apa.
- Kamu tertarik di bidang apa.
- Tujuan kamu membuat portfolio.

Contoh:

```html
Aku adalah mahasiswa Teknik Informatika yang sedang belajar membuat website.
Saat ini aku fokus memahami HTML, CSS, Python, dan dasar desain antarmuka.
```

### Skill

Cari:

```html
<section id="skill" class="section">
```

Kamu bisa tambah skill baru dengan menyalin card.

Contoh:

```html
<article class="card">
    <h3>JavaScript</h3>
    <p>Membuat website lebih interaktif seperti tombol, menu, dan validasi form.</p>
</article>
```

### Project

Cari:

```html
<section id="project" class="section">
```

Masukkan project latihanmu. Untuk awal, satu project sudah cukup.

Contoh project:

- Website portfolio pribadi.
- Halaman profil kampus.
- Web daftar tugas sederhana.
- Galeri foto sederhana.

## Yang harus kamu pahami dari CSS

Di `polesan.css`, bagian pentingnya:

- `.hero`: tampilan bagian paling atas.
- `.navbar`: menu navigasi.
- `.profile-photo`: bentuk dan ukuran foto profil.
- `.cards`: susunan kotak skill.
- `.project-card`: tampilan project.
- `@media`: aturan agar tampilan tetap rapi di HP.

Kalau mau ganti warna utama, cari kode warna seperti:

```css
#2f7d73
#f2b84b
#17212b
```

Ganti pelan-pelan satu per satu sambil lihat hasilnya di browser.

## Checklist sebelum portfolio dianggap rapi

- Nama sudah diganti semua.
- Foto profil sudah muncul.
- Email sudah benar.
- Link kampus bisa dibuka.
- Link LinkedIn bisa dibuka.
- Bagian Tentang Aku sudah memakai ceritamu sendiri.
- Skill sudah sesuai kemampuanmu.
- Project minimal ada satu.
- Dibuka di HP tampilannya tetap enak dibaca.
