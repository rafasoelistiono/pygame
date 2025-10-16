📘 **Pertemuan 4 – Animasi & Gerakan Otomatis (Pygame)**
🎯 **Kompetensi:** *Menggunakan gambar sebagai sprite dan menggerakkan objek secara otomatis*

---

## 🧩 A. Tujuan Pembelajaran

Setelah mengikuti pertemuan ini, siswa dapat:

1. Memahami konsep **gerakan otomatis** dalam animasi menggunakan Pygame.
2. Menggunakan **pygame.time.Clock()** untuk mengatur kecepatan frame (FPS).
3. Membuat **objek (sprite)** bergerak otomatis dan **memantul di tepi layar**.
4. Mengimplementasikan konsep tersebut dalam **mini project: bola memantul di layar**.

---

## 🧠 B. Konsep Dasar

### 1. Apa itu Animasi?

Animasi adalah perubahan posisi objek secara terus-menerus pada setiap frame agar tampak hidup.

### 2. Gerakan Otomatis

Objek dapat bergerak otomatis dengan mengubah posisi (koordinat) setiap frame, tanpa input keyboard.

### 3. Frame per Second (FPS)

FPS adalah jumlah gambar yang ditampilkan per detik.
Gunakan `pygame.time.Clock()` untuk mengontrol FPS.

Contoh:

```python
clock = pygame.time.Clock()
clock.tick(60)  # Batasi kecepatan hingga 60 frame per detik
```

### 4. Memantulkan Objek di Tepi Layar

Jika objek menyentuh tepi layar, arah gerak dibalik.
Misal, jika bola bergerak ke kanan dan menyentuh batas kanan, arah `x` dibalik menjadi kiri.

---

## 🧱 C. Contoh Program Dasar

### ⚙️ Contoh: Bola Bergerak & Memantul

```python
import pygame
import sys

# Inisialisasi Pygame
pygame.init()

# Ukuran layar
WIDTH, HEIGHT = 800, 600
screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Bola Memantul")

# Warna
WHITE = (255, 255, 255)

# Memuat gambar bola
ball = pygame.image.load("bola.png")   # Pastikan file bola.png ada di folder yang sama
ball_rect = ball.get_rect()

# Kecepatan bola
speed_x = 5
speed_y = 3

# Mengatur FPS
clock = pygame.time.Clock()

# Loop utama
while True:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Update posisi bola
    ball_rect.x += speed_x
    ball_rect.y += speed_y

    # Pantulan di tepi layar
    if ball_rect.right >= WIDTH or ball_rect.left <= 0:
        speed_x = -speed_x
    if ball_rect.bottom >= HEIGHT or ball_rect.top <= 0:
        speed_y = -speed_y

    # Menggambar ke layar
    screen.fill(WHITE)
    screen.blit(ball, ball_rect)

    pygame.display.flip()
    clock.tick(60)  # 60 FPS
```

---

## 🧮 D. Penjelasan Kode

| Bagian Kode                      | Penjelasan                                |
| -------------------------------- | ----------------------------------------- |
| `ball_rect = ball.get_rect()`    | Mendapatkan posisi & ukuran gambar bola   |
| `ball_rect.x += speed_x`         | Menggerakkan bola ke kanan/kiri           |
| `ball_rect.y += speed_y`         | Menggerakkan bola ke atas/bawah           |
| `if ball_rect.right >= WIDTH...` | Mengecek apakah bola menyentuh sisi layar |
| `speed_x = -speed_x`             | Membalik arah gerak horizontal            |
| `clock.tick(60)`                 | Mengatur FPS agar animasi halus           |

---

## 🧩 E. Latihan

### 🧠 Latihan 1 – Objek Bergerak Otomatis

Buat program sederhana yang menampilkan **sebuah gambar musuh (enemy.png)** yang bergerak otomatis dari kiri ke kanan, kemudian kembali ke kiri saat mencapai tepi layar.

**Tantangan tambahan:**
Tambahkan variabel `arah` untuk menentukan arah gerak, dan ubah gambar saat musuh berbalik arah.

---

### 🧠 Latihan 2 – Dua Bola Memantul

Gunakan dua gambar bola berbeda (`bola1.png`, `bola2.png`) yang keduanya:

* Bergerak otomatis dengan kecepatan berbeda.
* Memantul di tepi layar.
* Tidak saling bertabrakan (biarkan lewat saja).

---

### 🧠 Latihan 3 – Mini Project: Bola Memantul dengan Gaya

Buat program **“Bola Memantul di Layar”** dengan ketentuan:

1. Bola bergerak otomatis dan memantul.
2. Saat bola menyentuh tepi, warna latar belakang berubah acak.
3. Tampilkan kecepatan bola di pojok layar menggunakan `pygame.font`.

Contoh ide lanjutan:

* Tambahkan suara pantulan (`pygame.mixer.Sound`).
* Tambahkan gravitasi agar bola jatuh dan memantul ke bawah.

---

## 🏁 F. Penugasan (Untuk Nilai)

**Tugas individu:**
Buat animasi minimal 2 objek yang bergerak otomatis dan memantul di layar.
Tambahkan elemen kreatif seperti:

* Gambar sprite buatan sendiri.
* Latar belakang berganti warna.
* Objek dengan kecepatan berbeda.
