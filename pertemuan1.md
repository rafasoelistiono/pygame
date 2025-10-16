
````markdown
# 🎮 Belajar Pygame – Pertemuan 1 & 2

---

## 📘 Pertemuan 1 – Pengenalan Pygame

### 🎯 Tujuan
- Mengenal Pygame dan strukturnya.
- Membuat window game sederhana.
- Menggambar bentuk dasar (lingkaran, persegi, garis).
- Memahami **game loop**.

---

### 📚 Materi

#### 1. Instalasi Pygame
Jalankan perintah berikut di terminal:
```bash
pip install pygame
````

#### 2. Struktur Dasar Program Pygame

```python
import pygame

# Inisialisasi pygame
pygame.init()

# Buat layar
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Game Pertamaku")

# Warna (RGB)
WHITE = (255, 255, 255)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    screen.fill(WHITE)  # Background putih
    pygame.display.flip()

pygame.quit()
```

#### 3. Menggambar Bentuk Dasar

Tambahkan kode ini **di dalam game loop**, sebelum `pygame.display.flip()`:

```python
# Lingkaran merah
pygame.draw.circle(screen, (255, 0, 0), (400, 300), 50)

# Persegi panjang biru
pygame.draw.rect(screen, (0, 0, 255), (200, 150, 100, 50))

# Garis hijau
pygame.draw.line(screen, (0, 255, 0), (0, 0), (800, 600), 5)

titik_segitiga = [(100, 400), (300, 500), (500, 400)]
pygame.draw.polygon(screen, MERAH, titik_segitiga)
```

---

### 📝 Latihan

1. Ubah ukuran layar menjadi **500x500**.
2. Ganti background jadi **biru**.
3. Ganti judul window sesuai namamu.
4. Tambahkan **lingkaran kuning** di tengah layar.
5. Tambahkan **persegi panjang hijau** di pojok kiri atas.

---



