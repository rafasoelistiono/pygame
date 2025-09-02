

## 📘 Pertemuan 2 – Kontrol Keyboard

### 🎯 Tujuan

* Mengenal event keyboard di Pygame.
* Menggunakan `pygame.key.get_pressed()`.
* Membuat objek bergerak dengan tombol panah.
* Membuat batas agar objek tidak keluar layar.

---

### 📚 Materi

#### 1. Menggerakkan Objek dengan Keyboard

```python
import pygame

pygame.init()

# Setup layar
screen = pygame.display.set_mode((600, 400))
pygame.display.set_caption("Gerak Objek dengan Keyboard")

# Warna
WHITE = (255, 255, 255)
RED = (255, 0, 0)

# Posisi awal lingkaran
x, y = 300, 200
speed = 5

running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Mengecek tombol yang ditekan
    keys = pygame.key.get_pressed()
    if keys[pygame.K_LEFT] and x > 30:
        x -= speed
    if keys[pygame.K_RIGHT] and x < 600 - 30:
        x += speed
    if keys[pygame.K_UP] and y > 30:
        y -= speed
    if keys[pygame.K_DOWN] and y < 400 - 30:
        y += speed

    # Background
    screen.fill(WHITE)

    # Gambar lingkaran merah
    pygame.draw.circle(screen, RED, (x, y), 30)

    pygame.display.flip()

pygame.quit()
```

#### 2. Event KeyDown dan KeyUp

Untuk mendeteksi tombol sekali tekan/lepas:

```python
for event in pygame.event.get():
    if event.type == pygame.KEYDOWN:
        if event.key == pygame.K_SPACE:
            print("Spasi ditekan!")
    if event.type == pygame.KEYUP:
        if event.key == pygame.K_SPACE:
            print("Spasi dilepas!")
```

---

### 📝 Latihan

1. Ganti lingkaran merah menjadi **persegi panjang biru**.
2. Tambahkan batas agar objek tidak keluar layar.
3. Tambahkan fitur **Sprint Mode**: jika tombol **Shift** ditekan, objek bergerak 2x lebih cepat.

---
