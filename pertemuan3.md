# 🎮 Pertemuan 3 – Gambar & Sprite (Pygame)

## 🎯 Kompetensi
- Memahami cara menampilkan gambar di Pygame  
- Dapat mengubah ukuran dan posisi gambar  
- Dapat membuat dan menampilkan sprite (player dan musuh)

---

## 1️⃣ Konsep Dasar

Pada pertemuan sebelumnya, kita menggambar objek dengan bentuk dasar (`pygame.draw.rect`, `pygame.draw.circle`, dll).  
Sekarang, kita akan menampilkan **gambar (image)** dan mengubahnya menjadi **sprite** yang bisa bergerak.

---

## 2️⃣ Menampilkan Gambar

### 📘 Contoh Kode

```python
import pygame
import sys

# Inisialisasi Pygame
pygame.init()

# Membuat window
screen = pygame.display.set_mode((800, 600))
pygame.display.set_caption("Menampilkan Gambar")

# Load gambar
player_img = pygame.image.load("player.png")  # Pastikan file ada di folder yang sama
player_rect = player_img.get_rect()
player_rect.center = (400, 300)

# Game loop
running = True
while running:
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            running = False

    # Warna latar
    screen.fill((50, 50, 100))

    # Tampilkan gambar
    screen.blit(player_img, player_rect)

    # Update layar
    pygame.display.flip()

pygame.quit()
sys.exit()

# Ubah ukuran
player_img = pygame.transform.scale(player_img, (80, 80))

# Rotasi gambar
player_rotated = pygame.transform.rotate(player_img, 45)
